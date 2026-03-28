#!/usr/bin/env python3
"""Pretty table formatter for CLI output."""
import sys
def table(headers,rows,align=None):
    if not align: align=['<']*len(headers)
    widths=[len(h) for h in headers]
    for row in rows:
        for i,cell in enumerate(row): widths[i]=max(widths[i],len(str(cell)))
    sep='+-'+'-+-'.join('-'*w for w in widths)+'-+'
    def fmt_row(cells):
        parts=[]
        for i,(cell,w,a) in enumerate(zip(cells,widths,align)):
            s=str(cell)
            if a=='>': s=s.rjust(w)
            elif a=='^': s=s.center(w)
            else: s=s.ljust(w)
            parts.append(s)
        return '| '+' | '.join(parts)+' |'
    lines=[sep,fmt_row(headers),sep]
    for row in rows: lines.append(fmt_row(row))
    lines.append(sep)
    return '\n'.join(lines)
def main():
    headers=["Name","Language","Stars","License"]
    rows=[["linux","C",175000,"GPL-2.0"],["react","JavaScript",220000,"MIT"],
          ["tensorflow","Python",183000,"Apache-2.0"],["rust","Rust",92000,"MIT/Apache"]]
    print(table(headers,rows,align=['<','<','>','<']))
if __name__=="__main__": main()
