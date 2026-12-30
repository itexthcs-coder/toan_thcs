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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang1_p3_b6_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    rays_info = [('a', 30), ('b', 70), ('c', 120), ('d', 160)]
    r1_pair, r2_pair = random.sample(rays_info, 2)
    if r1_pair[1] > r2_pair[1]:
        r1_pair, r2_pair = r2_pair, r1_pair
    r1, d1 = r1_pair
    r2, d2 = r2_pair
    ans = d2 - d1
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1.1, font=\\tiny, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (3.0,0) arc (0:180:3.0) -- (-3.0,0) -- cycle;\n'
        '\\draw[line width=1pt] (2.0,0) arc (0:180:2.0);\n'
        '\\foreach \\k in {0,10,...,180} {\\draw[line width=1pt] (\\k:2.84)--(\\k:3.0);}\n'
        '\\draw[line width=1pt, ->] (O)--(150:3.7) node[above left] {$a$};\n'
        '\\draw[line width=1pt, ->] (O)--(110:3.7) node[above left] {$b$};\n'
        '\\draw[line width=1pt, ->] (O)--(60:3.7) node[above right] {$c$};\n'
        '\\draw[line width=1pt, ->] (O)--(20:3.7) node[above right] {$d$};\n'
        '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:3.28) {$\\k$};}\n'
        '\\foreach \\k in {0,20,...,180} {\\node[fill=white, inner sep=0.8pt] at (\\k:2.32) {$\\k$};}\n'
        '\\foreach \\k in {10,30,...,170} {\\node[fill=white, inner sep=0.8pt] at (180-\\k:2.64) {$\\k$};}\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    noidungcauhoi = ('Quan sát hình vẽ thước đo góc đặt tại đỉnh $%s$, biết trên vòng cung ngoài bốn tia $%sa, %sb, %sc, %sd$ lần lượt đi qua các vạch $30, 70, 120, 160$. Hỏi góc $\\widehat{%s%s%s}$ có số đo bằng bao nhiêu độ?\\\\\n%s' % (v, v, v, v, v, r1, v, r2, tikz))
    kq_str = str(ans)
    loigiai = ('Trên vòng cung ngoài, tia $%s%s$ đi qua vạch $%d$ và tia $%s%s$ đi qua vạch $%d$.\\\\\nDo đó số đo góc $\\widehat{%s%s%s}$ bằng: $%d^\\circ - %d^\\circ = %d^\\circ$. Vậy đáp án là $%d$.' % (v, r1, d1, v, r2, d2, r1, v, r2, d2, d1, ans, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
