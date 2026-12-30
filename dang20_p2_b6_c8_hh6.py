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


def bt_dang20_p2_b6_c8_hh6(self):
    ang1 = random.choice([30, 35, 45])
    ang_add = random.choice([65, 75, 85])
    ang2 = ang1 + ang_add
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (-2.4,0)--(2.4,0);\n'
        '\\draw[line width=1pt] (O)--(1.8,1.5) node[above right] {$A$};\n'
        '\\draw[line width=1pt, dashed] (O)--(-0.9,2.1) node[above left] {$B$};\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\node[right] at (2.4,0) {$x$};\n'
        '\\node[left] at (-2.4,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một cánh cửa đặt tại bản lề $O$ ban đầu đóng khít theo phương mép tường $Ox$. Khi mở cánh cửa đến vị trí $OA$, góc mở là $\\widehat{xOA} = %d^\\circ$; tiếp tục mở rộng thêm $%d^\\circ$ nữa để tới vị trí $OB$, ta được góc mở $\\widehat{xOB} = %d^\\circ$ (mép tường còn lại là tia đối $Oy$ như hình vẽ).\\\\\n%s' % (ang1, ang_add, ang2, tikz))
    p1 = (
        ('\\True Khi cửa mở ở vị trí $OA$, góc mở $\\widehat{xOA}$ là góc nhọn',
         'Đúng. Vì $\\widehat{xOA} = %d^\\circ < 90^\\circ$ nên là góc nhọn.' % ang1),
        ('Khi cửa mở ở vị trí $OA$, góc mở $\\widehat{xOA}$ là góc vuông',
         'Sai. $\\widehat{xOA} = %d^\\circ < 90^\\circ$ là góc nhọn.' % ang1),
    )
    p2 = (
        ('\\True Khi cửa mở đến vị trí $OB$, góc mở $\\widehat{xOB}$ là góc tù',
         'Đúng. Vì $\\widehat{xOB} = %d^\\circ + %d^\\circ = %d^\\circ$ thỏa mãn $90^\\circ < %d^\\circ < 180^\\circ$ nên là góc tù.' % (ang1, ang_add, ang2, ang2)),
        ('Khi cửa mở đến vị trí $OB$, góc mở $\\widehat{xOB}$ là góc nhọn',
         'Sai. $\\widehat{xOB} = %d^\\circ > 90^\\circ$ là góc tù.' % ang2),
    )
    p3 = (
        ('\\True Khi mở cánh cửa áp sát vào mép tường $Oy$ thì góc mở $\\widehat{xOy}$ là góc bẹt ($180^\\circ$)',
         'Đúng. Do $Ox$ và $Oy$ là hai tia đối nhau nên $\\widehat{xOy} = 180^\\circ$ là góc bẹt.'),
        ('Khi cửa đóng khít theo mép $Ox$, hai cạnh tạo thành góc vuông',
         'Sai. Khi cửa đóng khít, hai cạnh trùng nhau tạo thành góc không ($0^\\circ$).'),
    )
    p4 = (
        ('\\True Để mở từ vị trí $OB$ áp sát hẳn vào mép tường $Oy$, cần mở thêm một góc $%d^\\circ$' % (180 - ang2),
         'Đúng. Góc còn lại từ $OB$ tới $Oy$ là $180^\\circ - %d^\\circ = %d^\\circ$.' % (ang2, 180 - ang2)),
        ('Để từ vị trí $OA$ tạo được góc mở vuông ($90^\\circ$), cần mở thêm một góc $%d^\\circ$' % (90 - ang1 + 10),
         'Sai. Cần mở thêm $90^\\circ - %d^\\circ = %d^\\circ$.' % (ang1, 90 - ang1)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
