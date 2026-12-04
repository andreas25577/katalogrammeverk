-- Lua-filter for pandoc: gjør Digdirs DocBook-tabeller om til GitHub-Markdown og fjerner figurer.
-- Brukes av verktoy/hent-eksterne.sh.
local function cell_text(c)
  local parts = {}
  for _, b in ipairs(c.contents) do
    local s = pandoc.write(pandoc.Pandoc({b}), 'gfm', {wrap_text='none'})
    s = s:gsub('\n+$',''):gsub('\n', ' <br> '):gsub('|','\\|')
    table.insert(parts, s)
  end
  return table.concat(parts, ' <br> ')
end
local function rows_of(tbl)
  local rows = {}
  for _, r in ipairs(tbl.head.rows) do table.insert(rows, r) end
  for _, body in ipairs(tbl.bodies) do
    for _, r in ipairs(body.head) do table.insert(rows, r) end
    for _, r in ipairs(body.body) do table.insert(rows, r) end
  end
  return rows
end
function Table(tbl)
  local rows = rows_of(tbl)
  local ncol = #tbl.colspecs
  if ncol == 1 then
    local blocks = {}
    for _, r in ipairs(rows) do for _, b in ipairs(r.cells[1].contents) do table.insert(blocks, b) end end
    return blocks
  end
  local lines = {}
  for i, r in ipairs(rows) do
    local cells = {}
    for j = 1, ncol do cells[j] = r.cells[j] and cell_text(r.cells[j]) or '' end
    table.insert(lines, '| ' .. table.concat(cells, ' | ') .. ' |')
    if i == 1 then local sep = {} for j=1,ncol do sep[j]='---' end table.insert(lines, '| '..table.concat(sep,' | ')..' |') end
  end
  return pandoc.RawBlock('markdown', table.concat(lines, '\n'))
end
function CodeBlock(cb) if #cb.classes == 0 then cb.classes = {(cb.text:match('@prefix') or cb.text:match('%a+:%a')) and 'turtle' or 'text'} end return cb end
function Figure(f) return pandoc.Para({pandoc.Emph({pandoc.Str('[Figur utelatt]')})}) end
function Image(i) return pandoc.Emph({pandoc.Str('[Figur utelatt]')}) end
