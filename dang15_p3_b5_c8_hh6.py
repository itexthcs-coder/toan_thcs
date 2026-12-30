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


def bt_dang15_p3_b5_c8_hh6(self):
    v = random.choice(['O', 'A', 'M'])
    a = random.choice([2, 3, 4])
    b = random.choice([2, 3, 4])
    ans = (a + 1) * (b + 1)
    kq_str = str(ans)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt, ->] (O)--(4.3,0) node[right] {$x$};\n'
        '\\draw[line width=1pt, ->] (O)--(4.0,1.2) node[right] {$t_1$};\n'
        '\\draw[line width=1pt, ->] (O)--(3.4,2.1) node[above right] {$t_2$};\n'
        '\\draw[line width=1pt, ->] (O)--(2.2,3.0) node[above right] {$y$};\n'
        '\\draw[line width=1pt, ->] (O)--(0.9,3.3) node[above] {$s_1$};\n'
        '\\draw[line width=1pt, ->] (O)--(-0.4,3.1) node[above left] {$s_2$};\n'
        '\\fill (O) circle (1pt) node[below left] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % v
    noidungcauhoi = ('Cho góc $\\widehat{x%sz}$ không phải góc bẹt, trên đó theo thứ tự quay từ tia $%sx$ đến tia $%sz$ có tia $%sy$ nằm trong góc $\\widehat{x%sz}$, $%d$ tia nằm trong góc $\\widehat{x%sy}$ và $%d$ tia nằm trong góc $\\widehat{y%sz}$ (minh họa trường hợp $2$ tia mỗi bên như hình vẽ).\\\\\n%sTrong tất cả các góc có đỉnh $%s$ (hai cạnh là hai trong số các tia đã cho ở trên), có bao nhiêu góc chứa tia $%sy$ nằm hoàn toàn bên trong góc đó?' % (v, v, v, v, v, a, v, b, v, tikz, v, v))
    loigiai = ('Để góc tạo bởi hai tia chứa tia $%sy$ nằm hoàn toàn bên trong, một cạnh của góc phải thuộc nhóm các tia nằm về phía $%sx$ (gồm tia $%sx$ và $%d$ tia trong góc $\\widehat{x%sy}$, tất cả có $%d + 1 = %d$ tia) và cạnh còn lại phải thuộc nhóm các tia nằm về phía $%sz$ (gồm tia $%sz$ và $%d$ tia trong góc $\\widehat{y%sz}$, tất cả có $%d + 1 = %d$ tia).\\\\\nVậy số góc thỏa mãn yêu cầu là: $%d \\cdot %d = %d$ (góc).' % (v, v, v, a, v, a, a + 1, v, v, b, v, b, b + 1, a + 1, b + 1, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
