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


def bt_dang19_p2_b6_c8_hh6(self):
    base_ang = random.choice([25, 30, 35, 40])
    top_ang = 180 - 2 * base_ang
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.2,0);\n'
        '\\coordinate (A) at (2.1,1.3);\n'
        '\\draw[line width=1pt] (B)--(A)--(C);\n'
        '\\draw[line width=1pt, dashed] (B)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Mặt cắt phần mái của một ngôi nhà có dạng hình tam giác $ABC$ như hình vẽ, biết hai góc dốc ở hai bên chân mái đều bằng $\\widehat{ABC} = \\widehat{ACB} = %d^\\circ$ và góc ở đỉnh nóc mái là $\\widehat{BAC} = %d^\\circ$.\\\\\n%s' % (base_ang, top_ang, tikz))
    p1 = (
        ('\\True Góc ở đỉnh nóc mái $\\widehat{BAC}$ là góc tù',
         'Đúng. Vì $90^\\circ < %d^\\circ < 180^\\circ$ nên $\\widehat{BAC}$ là góc tù.' % top_ang),
        ('Góc ở đỉnh nóc mái $\\widehat{BAC}$ là góc nhọn',
         'Sai. $\\widehat{BAC} = %d^\\circ > 90^\\circ$ là góc tù.' % top_ang),
    )
    p2 = (
        ('\\True Hai góc dốc $\\widehat{ABC}$ và $\\widehat{ACB}$ bằng nhau và đều là góc nhọn',
         'Đúng. Cả hai góc đều bằng $%d^\\circ < 90^\\circ$ nên bằng nhau và đều là góc nhọn.' % base_ang),
        ('Góc $\\widehat{ABC}$ lớn hơn góc $\\widehat{BAC}$',
         'Sai. $\\widehat{ABC} = %d^\\circ < %d^\\circ = \\widehat{BAC}$.' % (base_ang, top_ang)),
    )
    p3 = (
        ('\\True Tổng số đo ba góc của khung mái $ABC$ bằng $180^\\circ$',
         'Đúng. Tổng ba góc là $%d^\\circ + %d^\\circ + %d^\\circ = 180^\\circ$.' % (top_ang, base_ang, base_ang)),
        ('Góc đỉnh nóc $\\widehat{BAC}$ nhỏ hơn góc bẹt đúng $%d^\\circ$' % (180 - top_ang + 10),
         'Sai. Góc đỉnh nóc $\\widehat{BAC}$ nhỏ hơn góc bẹt là $180^\\circ - %d^\\circ = %d^\\circ$.' % (top_ang, 180 - top_ang)),
    )
    p4 = (
        ('\\True Độ chênh lệch giữa góc đỉnh nóc $\\widehat{BAC}$ và góc dốc $\\widehat{ABC}$ là $%d^\\circ$' % (top_ang - base_ang),
         'Đúng. Hiệu số đo là $%d^\\circ - %d^\\circ = %d^\\circ$.' % (top_ang, base_ang, top_ang - base_ang)),
        ('Góc $\\widehat{BAC}$ lớn hơn góc vuông đúng $%d^\\circ$' % (top_ang - 90 + 15),
         'Sai. Góc $\\widehat{BAC}$ lớn hơn góc vuông là $%d^\\circ - 90^\\circ = %d^\\circ$.' % (top_ang, top_ang - 90)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
