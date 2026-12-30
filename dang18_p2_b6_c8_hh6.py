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


def bt_dang18_p2_b6_c8_hh6(self):
    ang1 = random.choice([28, 32, 36])
    ang2 = random.choice([12, 16, 20])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (B) at (2.4,0);\n'
        '\\coordinate (P) at (1.2,-2.2);\n'
        '\\coordinate (Q) at (3.6,-2.0);\n'
        '\\draw[line width=1pt] (-0.8,0)--(4.4,0);\n'
        '\\draw[line width=1pt, dashed] (A)--(P)--(B);\n'
        '\\draw[line width=1pt, dashed] (A)--(Q)--(B);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[above] {$B$};\n'
        '\\fill (P) circle (1pt) node[below] {$P$};\n'
        '\\fill (Q) circle (1pt) node[below] {$Q$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Trong một buổi tập sút phạt trước khung thành $AB$ (như sơ đồ dưới đây), cầu thủ thử sút từ hai vị trí: vị trí $P$ ở chính diện có góc sút $\\widehat{APB} = %d^\\circ$, vị trí $Q$ lệch sang bên có góc sút $\\widehat{AQB} = %d^\\circ$.\\\\\n%s' % (ang1, ang2, tikz))
    p1 = (
        ('\\True Góc sút tại $P$ rộng hơn góc sút tại $Q$ (tức là $\\widehat{APB} > \\widehat{AQB}$)',
         'Đúng. Vì $%d^\\circ > %d^\\circ$ nên $\\widehat{APB} > \\widehat{AQB}$.' % (ang1, ang2)),
        ('Góc sút tại $Q$ rộng hơn góc sút tại $P$',
         'Sai. $\\widehat{AQB} = %d^\\circ < %d^\\circ = \\widehat{APB}$.' % (ang2, ang1)),
    )
    p2 = (
        ('\\True Cả hai góc sút $\\widehat{APB}$ và $\\widehat{AQB}$ đều là góc nhọn',
         'Đúng. Vì $%d^\\circ < 90^\\circ$ và $%d^\\circ < 90^\\circ$ nên cả hai đều là góc nhọn.' % (ang1, ang2)),
        ('Góc sút tại chính diện $P$ là góc tù',
         'Sai. $\\widehat{APB} = %d^\\circ < 90^\\circ$ là góc nhọn.' % ang1),
    )
    p3 = (
        ('\\True Góc sút tại $P$ lớn hơn góc sút tại $Q$ đúng $%d^\\circ$' % (ang1 - ang2),
         'Đúng. Chênh lệch độ rộng hai góc sút là $%d^\\circ - %d^\\circ = %d^\\circ$.' % (ang1, ang2, ang1 - ang2)),
        ('Góc sút tại $Q$ bằng một nửa góc sút tại $P$' if ang1 != 2 * ang2 else 'Góc sút tại $Q$ lớn hơn góc sút tại $P$ đúng $%d^\\circ$' % (ang1 - ang2),
         'Sai. $\\widehat{APB} = %d^\\circ$ và $\\widehat{AQB} = %d^\\circ$.' % (ang1, ang2)),
    )
    p4 = (
        ('\\True Nếu một điểm $M$ nằm trên đoạn thẳng nối hai cột dọc $AB$ (khác $A, B$) thì $\\widehat{AMB}$ là góc bẹt ($180^\\circ$)',
         'Đúng. Khi $M$ nằm giữa $A$ và $B$, hai tia $MA$ và $MB$ đối nhau tạo thành góc bẹt $180^\\circ$.'),
        ('Góc $\\widehat{APB}$ nhỏ hơn góc vuông là $%d^\\circ$' % (90 - ang1 + 10),
         'Sai. Góc $\\widehat{APB}$ nhỏ hơn góc vuông là $90^\\circ - %d^\\circ = %d^\\circ$.' % (ang1, 90 - ang1)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
