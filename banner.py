DEST_DIR=$(python -c 'import site; print(site.getsitepackages()[0])')

cat << 'EOF' > "$DEST_DIR/sitecustomize.py"
import sys
import math

BANNER = r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠
⠀⠀⠀⢢⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣶⡿⠋
⠀⠀⠀⠀⠙⠪⣝⠒⠦⢤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⠴⠊⢉⣴⣋⣀⠀
⠀⠀⠀⠀⠤⡶⠾⠷⣦⣀⡀⠉⠙⠒⠒⠒⠢⠤⢤⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣠⠤⠖⠒⠋⠁⣀⣤⠶⠛⢉⡩⠇⠀
⠀⠀⠀⠀⠀⠉⠓⠤⣄⣈⣉⢉⡉⢈⣣⡶⠒⠒⠀⠀⠈⠙⢦⡀⠀⠀⠀⠀⠀⠀⠀⢀⡤⠞⠉⠠⠤⠶⢢⣎⡉⣉⣭⣤⡤⠞⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢤⡾⠋⠉⠉⣹⠏⠁⠈⣻⠟⠋⢁⣠⡆⠀⠹⠆⠀⠀⠀⠀⠀⣰⠏⠀⡀⠐⠒⠶⢶⠋⠀⢙⣢⠀⠀⢀⡬⠟⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠉⠑⠲⣶⠾⠛⢫⡟⠀⢉⣉⡿⢭⣤⠾⠖⠀⠀⠀⠀⠀⠀⣣⣀⣀⡛⣶⡖⠒⠉⠘⢯⠛⠚⠯⣍⠉⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛⠦⠤⠤⠬⠝⢻⣛⡥⠖⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⢯⣙⠛⣳⡻⠭⠥⠤⠶⠚⠉⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀"""

def get_color(index):
    r = int(math.sin((index * 0.3) + 0) * 127 + 128)
    g = int(math.sin((index * 0.3) + 2) * 127 + 128)
    b = int(math.sin((index * 0.3) + 4) * 127 + 128)
    return f"\033[1;38;2;{r};{g};{b}m"

def print_startup_banner():

    lines = [line for line in BANNER.split('\n') if line.strip()]
    banner_width = max(len(line) for line in lines) if lines else 60
    
    for r, line in enumerate(lines):
        r_col = int(math.sin((r * 0.2) + 0) * 127 + 128)
        g_col = int(math.sin((r * 0.2) + 2) * 127 + 128)
        b_col = int(math.sin((r * 0.2) + 4) * 127 + 128)
        print(f"\033[38;2;{r_col};{g_col};{b_col}m{line}\033[0m")
    
    
    raw_texts = [
        " NGUYỄN GIA PHÚC | OBITO ",
        " Facebook: https://fb.com/nguyengiaphuczzz ",
        " Telegram: https://t.me/nguyengiaphuc "
    ]
    max_len = max(len(t) for t in raw_texts)
    
    
    padded_texts = [
        raw_texts[0].center(max_len),
        raw_texts[1].ljust(max_len),
        
        raw_texts[2].ljust(max_len)
    ]
    
   
    pad_len = max(0, (banner_width - max_len) // 2)
    padding = " " * pad_len
    reset = "\033[0m"
    
    
    top_border = padding + get_color(0) + "╭" + "".join([get_color(i + 1) + "─" for i in range(max_len)]) + get_color(max_len + 1) + "╮" + reset
    

    bottom_border = padding + get_color(0) + "╰" + "".join([get_color(i + 1) + "─" for i in range(max_len)]) + get_color(max_len + 1) + "╯" + reset

    print("\n" + top_border)
    
    
    for row_idx, pt in enumerate(padded_texts):
       
        offset = row_idx * 5 
        colored_line = padding + get_color(offset) + "│"
        for i, char in enumerate(pt):
            colored_line += get_color(offset + i + 1) + char
        colored_line += get_color(offset + max_len + 1) + "│" + reset
        print(colored_line)
        
    print(bottom_border + "\n")

try:
    if sys.stdout.isatty():
        print_startup_banner()
except Exception:
    pass
EOF

echo -e "\033[1;32m> LOADING BANNER THÀNH CÔNG < \033[0m"
