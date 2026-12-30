import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def _tikz_3_doors():
    lines = [
        '\\begin{center}',
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]',
        '\\draw[line width=1pt] (0,0)--(7.4,0);',
    ]
    xs = [0.4, 2.8, 5.2]
    for idx, x0 in enumerate(xs, 1):
        lines.append('\\draw[line width=1pt] (%.1f,0) rectangle (%.1f,2.3);' % (x0, x0 + 1.8))
        lines.append('\\draw[line width=0.7pt] (%.1f,0.2) rectangle (%.1f,2.1);' % (x0 + 0.15, x0 + 1.65))
        lines.append('\\fill (%.2f,1.1) circle (1.5pt);' % (x0 + 1.48))
        lines.append('\\node[align=center] at (%.1f,1.5) {\\textbf{Ô cửa}\\\\\\textbf{$%d$}};' % (x0 + 0.9, idx))
    lines.append('\\end{tikzpicture}')
    lines.append('\\end{center}')
    return '\n'.join(lines)

def bt_dang19_p4_b5_c9_ds6(self):
    grand = random.choice(['xe đạp thể thao', 'máy tính bảng', 'bộ sách bách khoa'])
    small = random.choice(['hộp bút', 'gấu bông', 'bình nước'])
    b_move = random.choice(['Búa', 'Kéo', 'Giấy'])
    win_move = {'Búa': 'Giấy', 'Kéo': 'Búa', 'Giấy': 'Kéo'}[b_move]
    lose_move = {'Búa': 'Kéo', 'Kéo': 'Giấy', 'Giấy': 'Búa'}[b_move]
    opened = sorted(random.sample([1, 2, 3], 2))
    rem_door = [d for d in [1, 2, 3] if d not in opened][0]
    pic = _tikz_3_doors()
    noidungcauhoi = (
        'Trong trò chơi “Ô cửa bí mật” tại một hội chợ, người ta đặt phía sau $3$ ô cửa đánh số $1, 2, 3$ (minh họa như hình vẽ) gồm $1$ %s và $2$ %s. '
        'Trước khi mở cửa, hai thí sinh An và Bình chơi oẳn-tù-tì để giành quyền chọn ô cửa trước.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê tất cả các kết quả có thể về cách ra của An trong một ván oẳn-tù-tì. Nếu Bình ra %s, An cần ra gì để thắng ván này? Khi nào ván đấu hòa?\n'
        '\\item Khi người thắng oẳn-tù-tì chọn mở ngẫu nhiên $1$ trong $3$ ô cửa, hãy liệt kê các kết quả có thể về phần thưởng nhận được. Có chắc chắn nhận được %s ngay lần mở đầu tiên không?\n'
        '\\item Giả sử ô cửa số $%d$ và số $%d$ đã được mở trước và phía sau cả hai ô này đều là %s. Khi đó, sự kiện “Mở ô cửa số $%d$ nhận được %s” có chắc chắn xảy ra không? Giải thích.\n'
        '\\end{enumEX}'
    ) % (grand, small, pic, b_move, grand, opened[0], opened[1], small, rem_door, grand)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Trong mỗi ván oẳn-tù-tì, An có $3$ kết quả có thể là: Búa, Kéo, Giấy.\\\\\n'
        'Theo luật chơi (Búa thắng Kéo, Kéo thắng Giấy, Giấy thắng Búa), nếu Bình ra %s thì An cần ra %s để thắng; ván đấu hòa khi An cũng ra %s (còn nếu An ra %s thì An thua).\n'
        '\\item Các kết quả có thể về phần thưởng khi mở một ô cửa gồm $2$ khả năng: %s hoặc %s.\\\\\n'
        'Không thể đoán chắc chắn trước khi mở sẽ nhận được %s vì không biết nó nằm sau ô cửa nào.\n'
        '\\item Có. Vì tổng cộng chỉ có $2$ %s và $1$ %s sau $3$ ô cửa; khi hai ô cửa số $%d$ và $%d$ đều đã là %s thì ô cửa số $%d$ còn lại bắt buộc chứa %s.\n'
        '\\end{enumEX}'
    ) % (
        b_move, win_move, b_move, lose_move,
        grand, small, grand,
        small, grand, opened[0], opened[1], small, rem_door, grand
    )
    return _p4_wrap(noidungcauhoi, loigiai)
