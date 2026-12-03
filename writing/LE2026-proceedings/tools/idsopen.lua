--[[
idsopen.lua — pandoc filter that turns a LaTeX manuscript into an
IDSopen-conformant Word file. Run it BEFORE --citeproc and read the source
with `-f latex+raw_tex`, so that gb4e examples and \ref reach the filter.

What it does (guideline section in brackets):
  * writes heading numbers as text, "1.", "1.1", ... [4.1: no auto numbering]
  * numbers figures and tables separately, captions "Figure 1: ..." [7]
  * converts every figure to a 300 dpi TIFF for separate submission, and
    PDFs to PNG so Word can show them [7]
  * renders gb4e examples (\begin{exe} \ex ... \gll ... \glt ...) as
    numbered examples with word-aligned glosses [4.9]
  * numbers labelled display equations
  * resolves \ref, \eqref, \autoref, \cref to the numbers above
  * handles \begin{keywords} ... \end{keywords}
  * reports any LaTeX it had to drop, so nothing disappears silently

Metadata it reads (set by build.sh):
  idsopen-figdir   directory for the TIFF files and PNG previews
]]

local stringify = pandoc.utils.stringify

local labels = {}        -- label -> number string
local dropped = {}       -- raw LaTeX commands that did not survive
local counters = { fig = 0, tab = 0, ex = 0, eq = 0 }
local heading_nums = { 0, 0, 0, 0, 0, 0 }
local figdir = nil

-- Commands that only affect LaTeX layout; dropping them loses nothing.
local HARMLESS = {
  ["\\centering"] = true, ["\\noindent"] = true, ["\\hfill"] = true,
  ["\\smallskip"] = true, ["\\medskip"] = true, ["\\bigskip"] = true,
  ["\\clearpage"] = true, ["\\newpage"] = true, ["\\vspace"] = true,
  ["\\maketitle"] = true, ["\\label"] = true, ["\\bibliography"] = true,
  ["\\bibliographystyle"] = true, ["\\printbibliography"] = true,
  ["\\noautomath"] = true, ["\\raggedbottom"] = true,
  ["\\small"] = true, ["\\footnotesize"] = true,
}

local function warn(msg)
  io.stderr:write("[idsopen] " .. msg .. "\n")
end

local function note_dropped(raw)
  local cmd = raw:match("^%s*(\\begin{[%w*]+})") or raw:match("^%s*(\\[%a@]+%*?)")
  cmd = cmd or raw:sub(1, 30)
  if not HARMLESS[cmd] then
    dropped[cmd] = (dropped[cmd] or 0) + 1
  end
end

local function read_inlines(tex)
  local ok, doc = pcall(pandoc.read, tex, "latex")
  if not ok then
    warn("could not parse, kept as plain text: " .. tex)
    return pandoc.Inlines({ pandoc.Str(tex) })
  end
  return pandoc.utils.blocks_to_inlines(doc.blocks)
end

local function shell_quote(s)
  return "'" .. s:gsub("'", "'\\''") .. "'"
end

local function run(cmd)
  local ok = os.execute(cmd .. " >/dev/null 2>&1")
  if not ok then warn("command failed: " .. cmd) end
  return ok
end

------------------------------------------------------------------ headings

local function number_heading(h)
  if h.classes:includes("unnumbered") then return h end
  local level = h.level
  heading_nums[level] = heading_nums[level] + 1
  for i = level + 1, #heading_nums do heading_nums[i] = 0 end
  local parts = {}
  for i = 1, level do parts[#parts + 1] = tostring(heading_nums[i]) end
  local num = table.concat(parts, ".")
  if h.identifier ~= "" then labels[h.identifier] = num end
  local shown = level == 1 and (num .. ".") or num
  h.content:insert(1, pandoc.Str(shown .. "\t"))
  return h
end

------------------------------------------------------------------- figures

local function file_exists(path)
  local f = io.open(path, "r")
  if f then f:close() return true end
  return false
end

local function resolve(src)
  if file_exists(src) then return src end
  for _, dir in ipairs(PANDOC_STATE.resource_path or {}) do
    local p = dir .. "/" .. src
    if file_exists(p) then return p end
  end
  return nil
end

-- Export one image: TIFF for submission, PNG preview for PDF sources.
local function export_image(img, name)
  local src = resolve(img.src)
  if not src then
    warn("figure file not found: " .. img.src)
    return img
  end
  if not figdir then return img end
  local tif = figdir .. "/" .. name .. ".tif"
  -- Vector sources are rasterised at 600 dpi, so that a figure at the full
  -- 14.2 cm type area stays above the required 300 dpi.
  run(string.format(
    "magick -density 600 %s -background white -alpha remove -compress lzw %s",
    shell_quote(src .. "[0]"), shell_quote(tif)))
  if src:lower():match("%.pdf$") then
    local png = figdir .. "/preview/" .. name .. ".png"
    run(string.format("pdftoppm -r 300 -png -singlefile %s %s",
      shell_quote(src), shell_quote(png:gsub("%.png$", ""))))
    img.src = png
  end
  return img
end

local function caption_text(fig)
  return pandoc.utils.blocks_to_inlines(fig.caption.long)
end

local function number_figure(fig)
  counters.fig = counters.fig + 1
  local n = tostring(counters.fig)
  if fig.identifier ~= "" then labels[fig.identifier] = n end

  -- Subfigures: label them na, nb, ... and fold their captions into the main one.
  local sub_caps = pandoc.Inlines({})
  local letter = 0
  local images = pandoc.Inlines({})
  local function take_images(blocks, name)
    local i = 0
    pandoc.Blocks(blocks):walk({
      Image = function(img)
        i = i + 1
        local suffix = i > 1 and ("-" .. i) or ""
        images:insert(export_image(img, name .. suffix))
        images:insert(pandoc.Space())
      end,
    })
  end
  local has_sub = false
  for _, b in ipairs(fig.content) do
    if b.t == "Figure" then has_sub = true end
  end
  if has_sub then
    for _, b in ipairs(fig.content) do
      if b.t == "Figure" then
        letter = letter + 1
        local l = string.char(96 + letter)
        if b.identifier ~= "" then labels[b.identifier] = n .. l end
        take_images(b.content, "Figure_" .. n .. l)
        sub_caps:insert(pandoc.Space())
        sub_caps:insert(pandoc.Str("(" .. l .. ")"))
        sub_caps:insert(pandoc.Space())
        sub_caps:extend(caption_text(b))
      end
    end
  else
    take_images(fig.content, "Figure_" .. n)
  end

  local cap = pandoc.Inlines({ pandoc.Str("Figure " .. n .. ":"), pandoc.Space() })
  cap:extend(caption_text(fig))
  cap:extend(sub_caps)
  fig.caption = { long = { pandoc.Plain(cap) } }
  fig.content = { pandoc.Plain(images) }
  return fig
end

-------------------------------------------------------------------- tables

local function number_table(tbl, id)
  counters.tab = counters.tab + 1
  local n = tostring(counters.tab)
  if id and id ~= "" then labels[id] = n end
  if tbl.identifier ~= "" then labels[tbl.identifier] = n end
  local cap = pandoc.Inlines({ pandoc.Str("Table " .. n .. ":"), pandoc.Space() })
  cap:extend(pandoc.utils.blocks_to_inlines(tbl.caption.long))
  tbl.caption = { long = { pandoc.Plain(cap) } }
  return tbl
end

----------------------------------------------------------------- equations

local function number_equations(para)
  local changed = false
  local out = pandoc.Blocks({})
  local current = pandoc.Inlines({})
  local function flush()
    -- drop leading/trailing whitespace of the text paragraph
    while #current > 0 and (current[1].t == "Space" or current[1].t == "SoftBreak") do
      current:remove(1)
    end
    if #current > 0 then out:insert(pandoc.Para(current)) end
    current = pandoc.Inlines({})
  end
  for _, il in ipairs(para.content) do
    local label = il.t == "Math" and il.mathtype == "DisplayMath"
      and il.text:match("\\label{([^}]+)}")
    if label then
      changed = true
      flush()
      counters.eq = counters.eq + 1
      local n = tostring(counters.eq)
      labels[label] = n
      local tex = il.text:gsub("\\label{[^}]+}", "")
      out:insert(pandoc.Div(
        pandoc.Para({ pandoc.Str("\t"), pandoc.Math("InlineMath", "\\displaystyle " .. tex),
                      pandoc.Str("\t(" .. n .. ")") }),
        { ["custom-style"] = "Equation" }))
    else
      current:insert(il)
    end
  end
  flush()
  if changed then return out end
  return nil
end

------------------------------------------------------------------ examples

-- Split a gloss line into words; {braced groups} stay one word.
local function split_words(line)
  local words, buf, depth = {}, {}, 0
  for ch in line:gmatch(".") do
    if ch == "{" then depth = depth + 1 end
    if ch == "}" then depth = depth - 1 end
    if ch:match("%s") and depth == 0 then
      if #buf > 0 then words[#words + 1] = table.concat(buf) buf = {} end
    else
      buf[#buf + 1] = ch
    end
  end
  if #buf > 0 then words[#words + 1] = table.concat(buf) end
  for i, w in ipairs(words) do
    words[i] = w:match("^{(.*)}$") or w
  end
  return words
end

local function styled(inlines, style)
  return pandoc.Div(pandoc.Para(inlines), { ["custom-style"] = style })
end

-- Visible length of a LaTeX gloss word (commands stripped).
local function visible_len(tex)
  local plain = tex:gsub("\\%a+", ""):gsub("[{}]", "")
  return utf8.len(plain) or #plain
end

-- Characters of gloss text that fit on one line of the 14.2 cm type area
-- after the 14 mm example indent (Libertinus 11 pt, plus word spacing).
local GLOSS_LINE_CHARS = 68
local NUM_COL_CHARS = 5

-- One borderless table per line of words; the number sits in the first one.
local function gloss_tables(num, line1, line2)
  local w1, w2 = split_words(line1), split_words(line2)
  local ncol = math.max(#w1, #w2)
  local function cell(tex)
    if not tex or tex == "" then return { styled({}, "Gloss Cell") } end
    return { styled(read_inlines(tex), "Gloss Cell") }
  end
  -- break the word columns into chunks that fit on one line
  local chunks, cur, used = {}, {}, 0
  for i = 1, ncol do
    local width = math.max(visible_len(w1[i] or ""), visible_len(w2[i] or "")) + 2
    if #cur > 0 and used + width > GLOSS_LINE_CHARS then
      chunks[#chunks + 1] = cur
      cur, used = {}, 0
    end
    cur[#cur + 1] = { i = i, width = width }
    used = used + width
  end
  if #cur > 0 then chunks[#chunks + 1] = cur end

  local out = pandoc.Blocks({})
  local total = GLOSS_LINE_CHARS + NUM_COL_CHARS
  for k, chunk in ipairs(chunks) do
    local row1 = { { styled({ pandoc.Str(k == 1 and num or "") }, "Gloss Cell") } }
    local row2 = { cell(nil) }
    local aligns, widths = { pandoc.AlignLeft }, { NUM_COL_CHARS / total }
    for _, c in ipairs(chunk) do
      row1[#row1 + 1] = cell(w1[c.i])
      row2[#row2 + 1] = cell(w2[c.i])
      aligns[#aligns + 1] = pandoc.AlignLeft
      widths[#widths + 1] = c.width / total
    end
    local simple = pandoc.SimpleTable({}, aligns, widths, {}, { row1, row2 })
    out:insert(pandoc.utils.from_simple_table(simple))
  end
  return out
end

local function render_example(item)
  counters.ex = counters.ex + 1
  local num = "(" .. counters.ex .. ")"
  local label = item:match("\\label{([^}]+)}")
  if label then labels[label] = tostring(counters.ex) end
  item = item:gsub("\\label{[^}]+}", "")
  local judgment = item:match("^%s*%[([^%]]*)%]") or ""
  item = item:gsub("^%s*%[[^%]]*%]", "")
  -- gb4e judgment syntax \ex[*]{sentence}: drop the braces around the sentence
  if judgment ~= "" then
    local inner = item:match("^%s*(%b{})")
    if inner then item = inner:sub(2, -2) .. item:sub(#item:match("^%s*%b{}") + 1) end
  end

  local out = pandoc.Blocks({})
  local translation = item:match("\\glt%s*(.-)%s*$") or item:match("\\trans%s*(.-)%s*$")
  local body = item:gsub("\\glt.*$", ""):gsub("\\trans.*$", "")

  local l1, l2 = body:match("\\gll%s*(.-)%s*\\\\%s*(.-)%s*\\\\%s*$")
  if not l1 then l1, l2 = body:match("\\gll%s*(.-)%s*\\\\%s*(.-)%s*$") end
  if l1 then
    if judgment ~= "" then l1 = judgment .. l1 end
    out:extend(gloss_tables(num, l1, l2))
    if translation then
      local t = pandoc.Inlines({ pandoc.Str("\t") })
      t:extend(read_inlines(translation))
      out:insert(styled(t, "Example"))
    end
  else
    local text = body:gsub("^%s+", ""):gsub("%s+$", "")
    local inl = pandoc.Inlines({ pandoc.Str(num .. "\t" .. judgment) })
    inl:extend(read_inlines(text))
    if translation then
      inl:insert(pandoc.LineBreak())
      inl:insert(pandoc.Str("\t"))
      inl:extend(read_inlines(translation))
    end
    out:insert(styled(inl, "Example"))
  end
  return out
end

local function split_exe_items(body)
  local items, starts = {}, {}
  local i = 1
  while true do
    local s, e = body:find("\\ex", i, true)
    if not s then break end
    local nxt = body:sub(e + 1, e + 1)
    if not nxt:match("%a") then starts[#starts + 1] = { s, e } end
    i = e + 1
  end
  for k, se in ipairs(starts) do
    local stop = starts[k + 1] and (starts[k + 1][1] - 1) or #body
    items[#items + 1] = body:sub(se[2] + 1, stop)
  end
  return items
end

-- Split the body of an exe environment on \ex (not \exe, \exi).
local function render_exe(raw)
  local body = raw:match("\\begin{exe}(.*)\\end{exe}")
  if body:match("\\begin{xlist}") then
    warn("xlist sub-examples are not supported; rendered as flat examples")
    body = body:gsub("\\begin{xlist}", ""):gsub("\\end{xlist}", ""):gsub("\\exi%f[^%a]", "\\ex")
  end
  local out = pandoc.Blocks({})
  for _, item in ipairs(split_exe_items(body)) do out:extend(render_example(item)) end
  return out
end

------------------------------------------------------------------ keywords

local function render_keywords(raw)
  local body = raw:match("\\begin{keywords}(.-)\\end{keywords}")
  local inl = pandoc.Inlines({ pandoc.Strong({ pandoc.Str("Keywords:") }), pandoc.Space() })
  inl:extend(read_inlines(body))
  return styled(inl, "Keywords")
end

----------------------------------------------------------------- pass 1/2

local function pass_number(doc)
  return doc:walk({
    traverse = "topdown",
    Header = function(h) return number_heading(h), false end,
    Figure = function(f) return number_figure(f), false end,
    Div = function(d)
      if #d.content == 1 and d.content[1].t == "Table" then
        d.content[1] = number_table(d.content[1], d.identifier)
        return d, false
      end
    end,
    Table = function(t) return number_table(t), false end,
    RawBlock = function(rb)
      if rb.format ~= "latex" then return nil end
      if rb.text:match("^%s*\\begin{exe}") then return render_exe(rb.text), false end
      if rb.text:match("^%s*\\begin{keywords}") then return render_keywords(rb.text), false end
    end,
    Para = function(p)
      local r = number_equations(p)
      if r then return r, false end
    end,
  })
end

local REF_CMDS = { ref = true, eqref = true, autoref = true, cref = true, Cref = true }

local function pass_refs(doc)
  return doc:walk({
    traverse = "topdown",
    -- citations keep their LaTeX as fallback text; citeproc replaces it
    Cite = function() return nil, false end,
    RawInline = function(ri)
      if ri.format ~= "latex" then return nil end
      local cmd, key = ri.text:match("^\\(%a+)%*?{([^}]+)}$")
      if cmd and REF_CMDS[cmd] then
        local n = labels[key]
        if not n then
          warn("unresolved reference: " .. key)
          return pandoc.Str("??")
        end
        if cmd == "eqref" then return pandoc.Str("(" .. n .. ")") end
        return pandoc.Str(n)
      end
      note_dropped(ri.text)
      return {}
    end,
    RawBlock = function(rb)
      if rb.format == "latex" then
        -- The LaTeX reader keeps \bibliographystyle (it consumes \bibliography), so it
        -- marks where citeproc places the references; material after it (appendix,
        -- contact information) then stays after the references
        if rb.text:match("\\bibliographystyle{") or rb.text:match("\\bibliography{") then
          -- an explicit refs div suppresses reference-section-title, so add the heading
          return {
            pandoc.Header(1, "References", pandoc.Attr("references", { "unnumbered" })),
            pandoc.Div({}, pandoc.Attr("refs")),
          }
        end
        note_dropped(rb.text)
        return {}
      end
    end,
    -- pandoc without raw_tex turns \ref into a Link; handle that too
    Link = function(l)
      local key = l.attributes["reference"]
      if key and labels[key] then
        local n = labels[key]
        if l.attributes["reference-type"] == "eqref" then n = "(" .. n .. ")" end
        return pandoc.Str(n)
      end
    end,
  })
end

function Pandoc(doc)
  local dir = doc.meta["idsopen-figdir"]
  if dir then
    figdir = stringify(dir)
    os.execute("mkdir -p " .. shell_quote(figdir .. "/preview"))
  end
  doc = pass_number(doc)
  doc = pass_refs(doc)
  local list = {}
  for cmd, n in pairs(dropped) do list[#list + 1] = string.format("%s (x%d)", cmd, n) end
  table.sort(list)
  if #list > 0 then
    warn("LaTeX dropped from the Word file, check these: " .. table.concat(list, ", "))
  end
  warn(string.format("numbered %d figures, %d tables, %d examples, %d equations",
    counters.fig, counters.tab, counters.ex, counters.eq))
  return doc
end
