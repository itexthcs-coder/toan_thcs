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


def bt_dang1_p4_b6_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    da, db, dc = 30, 80, 140
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.1, font=\\tiny, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (3.0,0) arc (0:180:3.0) -- (-3.0,0) -- cycle;\n'
        '\\draw[line width=1pt] (2.0,0) arc (0:180:2.0);\n'
        '\\foreach \\k in {0,10,...,180} {\\draw[line width=1pt] (\\k:2.84)--(\\k:3.0);}\n'
        '\\draw[line width=1pt, ->] (O)--(-3.7,0) node[left] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(150:3.7) node[above left] {$a$};\n'
        '\\draw[line width=1pt, ->] (O)--(100:3.7) node[above] {$b$};\n'
        '\\draw[line width=1pt, ->] (O)--(40:3.7) node[above right] {$c$};\n'
        '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:3.28) {$\\k$};}\n'
        '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (\\k:2.32) {$\\k$};}\n'
        '\\foreach \\k in {10,30,...,170} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:2.64) {$\\k$};}\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    ask_pair = random.choice([('a', 30, 'c', 140), ('b', 80, 'c', 140), ('a', 30, 'b', 80)])
    r1, d1, r2, d2 = ask_pair
    diff = d2 - d1
    kind_diff = 'góc nhọn' if diff < 90 else ('góc vuông' if diff == 90 else 'góc tù')
    noidungcauhoi = (
        'Quan sát hình vẽ thước đo góc đặt tại đỉnh $%s$, trong đó tia $%sx$ đi qua vạch $0$ ở vòng cung ngoài (bên trái), ba tia $%sa, %sb, %sc$ lần lượt đi qua các vạch $30, 80, 140$ trên vòng cung ngoài:\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Đọc số đo và phân loại (nhọn, vuông, tù, bẹt) các góc $\\widehat{x%sa}$, $\\widehat{x%sb}$ và $\\widehat{x%sc}$.\n'
        '\\item Tính số đo góc $\\widehat{%s%s%s}$ (tạo bởi hai tia $%s%s$ và $%s%s$), từ đó so sánh góc $\\widehat{%s%s%s}$ với góc vuông và xếp loại góc đó.\n'
        '\\end{enumEX}'
    ) % (v, v, v, v, v, tikz, v, v, v, r1, v, r2, v, r1, v, r2, r1, v, r2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì tia $%sx$ đi qua vạch $0$ của vòng cung ngoài nên ta đọc kết quả trên vòng cung ngoài:\\\\\n'
        '- $\\widehat{x%sa} = 30^\\circ$ (vì $0^\\circ < 30^\\circ < 90^\\circ$ nên là góc nhọn);\\\\\n'
        '- $\\widehat{x%sb} = 80^\\circ$ (vì $0^\\circ < 80^\\circ < 90^\\circ$ nên là góc nhọn);\\\\\n'
        '- $\\widehat{x%sc} = 140^\\circ$ (vì $90^\\circ < 140^\\circ < 180^\\circ$ nên là góc tù).\n'
        '\\item Số đo góc $\\widehat{%s%s%s}$ là: $%d^\\circ - %d^\\circ = %d^\\circ$.\\\\\n'
        'Vì $%d^\\circ %s 90^\\circ$ nên góc $\\widehat{%s%s%s}$ %s và là %s.\n'
        '\\end{enumEX}'
    ) % (v, v, v, v, r1, v, r2, d2, d1, diff, diff, ('<' if diff < 90 else '>'), r1, v, r2, ('nhỏ hơn góc vuông' if diff < 90 else 'lớn hơn góc vuông'), kind_diff)
    return _p4_wrap(noidungcauhoi, loigiai)
