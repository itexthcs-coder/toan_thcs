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
def bt_dang17_p2_b3_c8_hh6(self):
    ruler_len = random.choice([20, 30])
    broken = random.choice([2, 3, 4])
    v1 = random.choice([16, 18, 19])
    am = v1 - broken
    v2 = random.choice([12, 14, 15])
    c2 = random.choice([2, 3])
    mb = v2 - c2
    ab = am + mb
    noidungcauhoi = ('Một thước thẳng ban đầu dài $%d\\text{ cm}$ nhưng bị gãy mất một mẩu ở đầu vạch $0$. Để đo chiều dài một thanh gỗ thẳng $AB$ dài hơn chiếc thước, bác thợ mộc đánh dấu điểm $M$ nằm giữa $A$ và $B$, đặt đầu $A$ trùng với vạch $%d\\text{ cm}$ thì $M$ trùng với vạch $%d\\text{ cm}$; tiếp theo đặt điểm $M$ trùng với vạch $%d\\text{ cm}$ thì đầu $B$ trùng với vạch $%d\\text{ cm}$.' % (ruler_len, broken, v1, c2, v2))
    pair1 = (
        ('\\True Chiều dài phần $AM$ của thanh gỗ bằng $%d\\text{ cm}$' % am,
         'Đúng. Vì $A$ trùng vạch $%d\\text{ cm}$ và $M$ trùng vạch $%d\\text{ cm}$ nên $AM = %d - %d = %d\\text{ (cm)}$.' % (broken, v1, v1, broken, am)),
        ('Chiều dài phần $AM$ của thanh gỗ bằng $%d\\text{ cm}$' % v1,
         'Sai. Thước bị gãy đầu vạch $0$ và đặt $A$ ở vạch $%d\\text{ cm}$, nên $AM = %d - %d = %d\\text{ (cm)}$.' % (broken, v1, broken, am)),
    )
    pair2 = (
        ('\\True Chiều dài phần $MB$ của thanh gỗ bằng $%d\\text{ cm}$' % mb,
         'Đúng. Ta có $MB = %d - %d = %d\\text{ (cm)}$.' % (v2, c2, mb)),
        ('Chiều dài phần $MB$ dài hơn phần $AM$' if am >= mb else 'Chiều dài phần $MB$ bằng phần $AM$',
         'Sai. Ta có $AM = %d\\text{ cm}$ và $MB = %d\\text{ cm}$, nên hai đoạn này không thỏa mãn so sánh đó.' % (am, mb)),
    )
    pair3 = (
        ('\\True Tổng chiều dài thanh gỗ $AB$ bằng $%d\\text{ cm}$' % ab,
         'Đúng. Vì $M$ nằm giữa $A$ và $B$ nên $AB = AM + MB = %d + %d = %d\\text{ (cm)}$.' % (am, mb, ab)),
        ('Tổng chiều dài thanh gỗ $AB$ bằng $%d\\text{ cm}$' % (v1 + v2),
         'Sai. Không được cộng trực tiếp $%d + %d$ vì đầu đo đặt tại vạch $%d\\text{ cm}$ và $%d\\text{ cm}$; kết quả đúng là $%d + %d = %d\\text{ (cm)}$.' % (v1, v2, broken, c2, am, mb, ab)),
    )
    pair4 = (
        ('\\True Nếu chiều dài thanh gỗ lớn hơn chiều dài thước ban đầu thì phần chênh lệch là $%d\\text{ cm}$' % (ab - ruler_len) if ab > ruler_len else '\\True Thanh gỗ $AB$ ngắn hơn hoặc bằng chiều dài chiếc thước ban đầu $%d\\text{ cm}$' % ruler_len,
         ('Đúng. Thanh gỗ dài $%d\\text{ cm}$, lớn hơn thước ban đầu ($%d\\text{ cm}$) là $%d - %d = %d\\text{ (cm)}$.' % (ab, ruler_len, ab, ruler_len, ab - ruler_len)) if ab > ruler_len else ('Đúng. $AB = %d\\text{ cm} \\le %d\\text{ cm}$.' % (ab, ruler_len))),
        ('Thanh gỗ $AB$ ngắn hơn chiếc thước ban đầu ($%d\\text{ cm}$)' % ruler_len if ab >= ruler_len else 'Thanh gỗ $AB$ dài hơn chiếc thước ban đầu ($%d\\text{ cm}$)' % ruler_len,
         ('Sai. Vì $AB = %d\\text{ cm} \\ge %d\\text{ cm}$ nên thanh gỗ không ngắn hơn chiếc thước ban đầu.' % (ab, ruler_len)) if ab >= ruler_len else ('Sai. Vì $AB = %d\\text{ cm} < %d\\text{ cm}$ nên thanh gỗ ngắn hơn chiếc thước ban đầu.' % (ab, ruler_len))),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
