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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')
def bt_dang16_p2_b3_c8_hh6(self):
    n_islands = 5
    built = random.choice([1, 2])
    max_bridges = int(sp.binomial(n_islands, 2))
    min_total = n_islands - 1
    need_more = min_total - built
    if built == 1:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0.5,1.2);\n'
            '\\coordinate (B) at (2.1,2.1);\n'
            '\\coordinate (C) at (4.2,1.9);\n'
            '\\coordinate (D) at (2.2,0.3);\n'
            '\\coordinate (E) at (3.9,0.7);\n'
            '\\draw[line width=1.4pt] (A)--(B);\n'
            '\\fill (A) circle (1.5pt) node[left] {$A$};\n'
            '\\fill (B) circle (1.5pt) node[above] {$B$};\n'
            '\\fill (C) circle (1.5pt) node[right] {$C$};\n'
            '\\fill (D) circle (1.5pt) node[below] {$D$};\n'
            '\\fill (E) circle (1.5pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        built_desc = 'một cây cầu nối hai đảo $A$ và $B$ (biểu thị bởi đoạn thẳng $AB$)'
    else:
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0.5,1.2);\n'
            '\\coordinate (B) at (2.1,2.1);\n'
            '\\coordinate (C) at (4.2,1.9);\n'
            '\\coordinate (D) at (2.2,0.3);\n'
            '\\coordinate (E) at (3.9,0.7);\n'
            '\\draw[line width=1.4pt] (A)--(B);\n'
            '\\draw[line width=1.4pt] (C)--(E);\n'
            '\\fill (A) circle (1.5pt) node[left] {$A$};\n'
            '\\fill (B) circle (1.5pt) node[above] {$B$};\n'
            '\\fill (C) circle (1.5pt) node[right] {$C$};\n'
            '\\fill (D) circle (1.5pt) node[below] {$D$};\n'
            '\\fill (E) circle (1.5pt) node[right] {$E$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )
        built_desc = 'hai cây cầu nối hai đảo $A$ với $B$ và hai đảo $C$ với $E$ (biểu thị bởi hai đoạn thẳng $AB$ và $CE$)'
    noidungcauhoi = ('Có $5$ hòn đảo biểu thị bởi $5$ điểm $A, B, C, D, E$ như hình vẽ dưới đây. Người ta đã xây sẵn %s. Biết mỗi cây cầu nối trực tiếp hai đảo là một đoạn thẳng:\\\\\n%s' % (built_desc, tikz))
    pair1 = (
        ('\\True Nếu nối trực tiếp mỗi cặp hai đảo bằng một cây cầu thì cần có tất cả $10$ cây cầu' % (),
         'Đúng. Số đoạn thẳng nối từng cặp $2$ điểm trong $5$ điểm là $\\dfrac{5 \\cdot 4}{2} = 10$ (cây cầu).' % ()),
        ('Nếu nối trực tiếp mỗi cặp hai đảo bằng một cây cầu thì cần có tất cả $20$ cây cầu' % (),
         'Sai. Vì cầu nối $A$ với $B$ cũng chính là cầu nối $B$ với $A$ (đoạn thẳng $AB$ và $BA$ là một), nên chỉ có $\\dfrac{5 \\cdot 4}{2} = 10$ cây cầu.' % ()),
    )
    pair2 = (
        ('\\True Để đi lại được giữa tất cả $5$ hòn đảo qua các cây cầu thì tổng số cây cầu tối thiểu phải có là $4$ cây cầu' % (),
         'Đúng. Để liên thông được $5$ đảo với số cầu ít nhất, ta cần nối thành chuỗi liên tiếp (không tạo vòng khép kín) nên cần tối thiểu $5 - 1 = 4$ (cây cầu).' % ()),
        ('Để đi lại được giữa tất cả $5$ hòn đảo qua các cây cầu thì cần tối thiểu $5$ cây cầu' % (),
         'Sai. Nếu dùng $5$ cây cầu sẽ tạo thành ít nhất một chu trình khép kín dư thừa; thực tế chỉ cần tối thiểu $5 - 1 = 4$ cây cầu.' % ()),
    )
    pair3 = (
        ('\\True Số cây cầu ít nhất cần xây thêm để có thể đi lại giữa $5$ hòn đảo là $%d$ cây cầu' % need_more,
         'Đúng. Tổng số cầu tối thiểu là $4$ cây cầu, đã xây sẵn $%d$ cây cầu không tạo vòng khép kín, nên cần xây thêm ít nhất $4 - %d = %d$ (cây cầu).' % (built, built, need_more)),
        ('Cần phải xây thêm ít nhất $%d$ cây cầu nữa mới có thể đi lại giữa $5$ hòn đảo' % (need_more + 1),
         'Sai. Vì đã có sẵn $%d$ cây cầu hợp lệ, ta chỉ cần xây thêm $4 - %d = %d$ cây cầu nối các phần rời nhau lại thành một hệ thống liên thông.' % (built, built, need_more)),
    )
    pair4 = (
        ('\\True Nếu muốn xây cầu nối mọi cặp đảo chưa có cầu nối trực tiếp thì cần xây thêm $%d$ cây cầu' % (max_bridges - built),
         'Đúng. Tổng cộng có $10$ cặp đảo, đã xây sẵn $%d$ cây cầu, nên còn thiếu $10 - %d = %d$ (cây cầu).' % (built, built, max_bridges - built)),
        ('Nếu nối thêm cầu $BC$ và $CD$ thì trên sơ đồ mới, có thể đi từ đảo $A$ đến đảo $E$ ngay cả khi $CE$ chưa xây' if built == 1 else 'Với các cây cầu có sẵn, từ đảo $A$ có thể đi qua cầu để đến đảo $D$',
         'Sai. Nếu nối $BC$ và $CD$ khi chưa có cầu tới $E$ thì vẫn chưa đi được đến $E$.' if built == 1 else 'Sai. Đảo $D$ chưa có cây cầu nào nối tới bất kì đảo nào khác trong $A, B, C, E$.'),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
