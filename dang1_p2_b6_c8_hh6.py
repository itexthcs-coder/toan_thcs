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


def bt_dang1_p2_b6_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    side = random.choice(['left', 'right'])
    if side == 'left':
        # Ox ben trai (0 vong ngoai): a=40, b=90, c=140
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1.1, font=\\tiny, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (3.0,0) arc (0:180:3.0) -- (-3.0,0) -- cycle;\n'
            '\\draw[line width=1pt] (2.0,0) arc (0:180:2.0);\n'
            '\\foreach \\k in {0,10,...,180} {\\draw[line width=1pt] (\\k:2.84)--(\\k:3.0);}\n'
            '\\draw[line width=1pt, ->] (O)--(-3.7,0) node[left] {$x$};\n'
            '\\draw[line width=1pt, ->] (O)--(140:3.7) node[above left] {$a$};\n'
            '\\draw[line width=1pt, ->] (O)--(90:3.7) node[above] {$b$};\n'
            '\\draw[line width=1pt, ->] (O)--(40:3.7) node[above right] {$c$};\n'
            '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:3.28) {$\\k$};}\n'
            '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (\\k:2.32) {$\\k$};}\n'
            '\\foreach \\k in {10,30,...,170} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:2.64) {$\\k$};}\n'
            '\\fill (O) circle (1pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % v
        noidungcauhoi = ('Quan sát hình vẽ thước đo góc đặt tại đỉnh $%s$, trong đó tia $%sx$ đi qua vạch $0$ ở vòng cung ngoài (bên trái) và có ba tia $%sa, %sb, %sc$ đi qua các vạch như hình vẽ.\\\\\n%s' % (v, v, v, v, v, tikz))
        p1 = (
            ('\\True Số đo góc $\\widehat{x%sa}$ bằng $40^\\circ$' % v,
             'Đúng. Tia $%sx$ đi qua vạch $0$ ở vòng cung ngoài nên đọc ở vòng ngoài tại tia $%sa$ được $40^\\circ$.' % (v, v)),
            ('Số đo góc $\\widehat{x%sa}$ bằng $140^\\circ$' % v,
             'Sai. $140$ là số ở vòng cung trong; vì tia $%sx$ đi qua vạch $0$ ở vòng cung ngoài nên $\\widehat{x%sa} = 40^\\circ$.' % (v, v)),
        )
        p2 = (
            ('\\True Góc $\\widehat{x%sb}$ là góc vuông có số đo bằng $90^\\circ$' % v,
             'Đúng. Tia $%sb$ đi qua vạch $90$ nên $\\widehat{x%sb} = 90^\\circ$ là góc vuông.' % (v, v)),
            ('Góc $\\widehat{x%sb}$ là góc tù' % v,
             'Sai. Tia $%sb$ đi qua vạch $90$ nên $\\widehat{x%sb} = 90^\\circ$ là góc vuông.' % (v, v)),
        )
        p3 = (
            ('\\True Số đo góc $\\widehat{x%sc}$ bằng $140^\\circ$ và đây là góc tù' % v,
             'Đúng. Đọc ở vòng ngoài tại tia $%sc$ được $140^\\circ$; vì $90^\\circ < 140^\\circ < 180^\\circ$ nên $\\widehat{x%sc}$ là góc tù.' % (v, v)),
            ('Số đo góc $\\widehat{x%sc}$ bằng $40^\\circ$ và đây là góc nhọn' % v,
             'Sai. $40$ là chỉ số của vòng trong; đọc ở vòng ngoài được $\\widehat{x%sc} = 140^\\circ$ (góc tù).' % v),
        )
        p4 = (
            ('\\True Trong ba góc $\\widehat{x%sa}, \\widehat{x%sb}, \\widehat{x%sc}$, ta có $\\widehat{x%sa} < \\widehat{x%sb} < \\widehat{x%sc}$' % (v, v, v, v, v, v),
             'Đúng. Vì $40^\\circ < 90^\\circ < 140^\\circ$ nên $\\widehat{x%sa} < \\widehat{x%sb} < \\widehat{x%sc}$.' % (v, v, v)),
            ('Góc $\\widehat{x%sc}$ nhỏ hơn góc $\\widehat{x%sa}$ vì $40^\\circ < 140^\\circ$' % (v, v),
             'Sai. $\\widehat{x%sa} = 40^\\circ < 140^\\circ = \\widehat{x%sc}$ nên góc $\\widehat{x%sc}$ lớn hơn góc $\\widehat{x%sa}$.' % (v, v, v, v)),
        )
    else:
        # Oy ben phai (0 vong trong): m=50, n=90, p=150
        tikz = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1.1, font=\\tiny, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\draw[line width=1pt] (3.0,0) arc (0:180:3.0) -- (-3.0,0) -- cycle;\n'
            '\\draw[line width=1pt] (2.0,0) arc (0:180:2.0);\n'
            '\\foreach \\k in {0,10,...,180} {\\draw[line width=1pt] (\\k:2.84)--(\\k:3.0);}\n'
            '\\draw[line width=1pt, ->] (O)--(3.7,0) node[right] {$y$};\n'
            '\\draw[line width=1pt, ->] (O)--(50:3.7) node[above right] {$m$};\n'
            '\\draw[line width=1pt, ->] (O)--(90:3.7) node[above] {$n$};\n'
            '\\draw[line width=1pt, ->] (O)--(150:3.7) node[above left] {$p$};\n'
            '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:3.28) {$\\k$};}\n'
            '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (\\k:2.32) {$\\k$};}\n'
            '\\foreach \\k in {10,30,...,170} {\\node[fill=white, inner sep=0.8pt] at (\\k:2.64) {$\\k$};}\n'
            '\\fill (O) circle (1pt) node[below] {$%s$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        ) % v
        noidungcauhoi = ('Quan sát hình vẽ thước đo góc đặt tại đỉnh $%s$, trong đó tia $%sy$ đi qua vạch $0$ ở vòng cung trong (bên phải) và có ba tia $%sm, %sn, %sp$ đi qua các vạch như hình vẽ.\\\\\n%s' % (v, v, v, v, v, tikz))
        p1 = (
            ('\\True Số đo góc $\\widehat{y%sm}$ bằng $50^\\circ$' % v,
             'Đúng. Tia $%sy$ đi qua vạch $0$ ở vòng cung trong nên đọc ở vòng trong tại tia $%sm$ được $50^\\circ$.' % (v, v)),
            ('Số đo góc $\\widehat{y%sm}$ bằng $130^\\circ$' % v,
             'Sai. Phải đọc ở vòng cung trong (cùng vòng với vạch $0$ của tia $%sy$), nên $\\widehat{y%sm} = 50^\\circ$.' % (v, v)),
        )
        p2 = (
            ('\\True Góc $\\widehat{y%sn}$ là góc vuông' % v,
             'Đúng. Tia $%sn$ đi qua vạch $90$ nên $\\widehat{y%sn} = 90^\\circ$ là góc vuông.' % (v, v)),
            ('Góc $\\widehat{y%sn}$ không phải là góc vuông' % v,
             'Sai. Vì tia $%sn$ đi qua vạch $90$ nên $\\widehat{y%sn} = 90^\\circ$ là góc vuông.' % (v, v)),
        )
        p3 = (
            ('\\True Số đo góc $\\widehat{y%sp}$ bằng $150^\\circ$ và đây là góc tù' % v,
             'Đúng. Đọc ở vòng cung trong tại tia $%sp$ được $150^\\circ$; vì $90^\\circ < 150^\\circ < 180^\\circ$ nên là góc tù.' % v),
            ('Số đo góc $\\widehat{y%sp}$ bằng $30^\\circ$ và đây là góc nhọn' % v,
             'Sai. Đọc đúng ở vòng cung trong tại tia $%sp$ được $150^\\circ$ (góc tù).' % v),
        )
        p4 = (
            ('\\True Ta có $\\widehat{y%sm} < \\widehat{y%sn} < \\widehat{y%sp}$' % (v, v, v),
             'Đúng. Vì $50^\\circ < 90^\\circ < 150^\\circ$ nên $\\widehat{y%sm} < \\widehat{y%sn} < \\widehat{y%sp}$.' % (v, v, v)),
            ('Góc $\\widehat{y%sm}$ lớn hơn góc $\\widehat{y%sp}$' % (v, v),
             'Sai. Vì $50^\\circ < 150^\\circ$ nên $\\widehat{y%sm} < \\widehat{y%sp}$.' % (v, v)),
        )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
