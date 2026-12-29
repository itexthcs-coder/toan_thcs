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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang5_p2_b1_c8_hh6(self):
    labels = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q', 'x', 'y'], 4)
    la, lb, lc, ld = labels[0], labels[1], labels[2], labels[3]
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[step=0.8cm, dotted, line width=0.5pt] (0,0) grid (4.8,3.2);\n'
        '\\draw[line width=1pt] (0,0.8)--(4.8,3.2) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0,0)--(4.8,2.4) node[right] {$%s$};\n'
        '\\draw[line width=1pt] (0.8,0)--(0.8,3.2) node[above] {$%s$};\n'
        '\\draw[line width=1pt] (3.2,0)--(3.2,3.2) node[above] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (la, lb, lc, ld)
    noidungcauhoi = ('Quan sát bốn đường thẳng $%s, %s, %s, %s$ được vẽ trên lưới ô vuông dưới đây.\\\\\n%s' % (la, lb, lc, ld, tikz))
    pair1 = (
        ('\\True Đường thẳng $%s$ và đường thẳng $%s$ song song với nhau ($%s // %s$)' % (la, lb, la, lb),
         'Đúng. Trên lưới ô vuông, cả $%s$ và $%s$ đều đi ngang $2$ ô vuông rồi lên $1$ ô vuông nên chúng không cắt nhau và song song với nhau ($%s // %s$).' % (la, lb, la, lb)),
        ('Đường thẳng $%s$ và đường thẳng $%s$ cắt nhau tại một điểm ở ngoài lưới ô vuông' % (la, lb),
         'Sai. Hai đường thẳng $%s$ và $%s$ song song với nhau ($%s // %s$) nên không có điểm chung nào kể cả khi kéo dài.' % (la, lb, la, lb)),
    )
    pair2 = (
        ('\\True Đường thẳng $%s$ và đường thẳng $%s$ song song với nhau ($%s // %s$)' % (lc, ld, lc, ld),
         'Đúng. Hai đường thẳng $%s$ và $%s$ cùng đi theo đường lưới thẳng đứng cách nhau $3$ ô vuông nên chúng song song với nhau ($%s // %s$).' % (lc, ld, lc, ld)),
        ('Đường thẳng $%s$ và đường thẳng $%s$ cắt nhau' % (lc, ld),
         'Sai. Hai đường thẳng $%s$ và $%s$ nằm trên hai đường kẻ dọc của lưới ô vuông nên song song với nhau.' % (lc, ld)),
    )
    pair3 = (
        ('\\True Trong bốn đường thẳng đã cho có đúng $2$ cặp đường thẳng song song' % (),
         'Đúng. Có đúng $2$ cặp đường thẳng song song là ($%s$ và $%s$) và ($%s$ và $%s$).' % (la, lb, lc, ld)),
        ('Trong bốn đường thẳng đã cho chỉ có duy nhất $1$ cặp đường thẳng song song' % (),
         'Sai. Có $2$ cặp đường thẳng song song là $%s // %s$ và $%s // %s$.' % (la, lb, lc, ld)),
    )
    pair4 = (
        ('\\True Bốn đường thẳng $%s, %s, %s, %s$ tạo với nhau tất cả $4$ giao điểm' % (la, lb, lc, ld),
         'Đúng. Cặp $%s, %s$ song song ($0$ giao điểm), cặp $%s, %s$ song song ($0$ giao điểm); mỗi đường $%s, %s$ lần lượt cắt cả $%s$ và $%s$ tạo thành $2 \\cdot 2 = 4$ giao điểm phân biệt.' % (la, lb, lc, ld, la, lb, lc, ld)),
        ('Đường thẳng $%s$ song song với đường thẳng $%s$' % (lb, ld),
         'Sai. Đường thẳng $%s$ cắt đường thẳng $%s$ tại một giao điểm nằm trên lưới ô vuông.' % (lb, ld)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
