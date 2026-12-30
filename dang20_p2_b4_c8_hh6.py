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


def bt_dang20_p2_b4_c8_hh6(self):
    # Real-world 5: Cam cot den tren duong thang qua he thong trung diem
    q = random.choice([12, 16, 20, 24])
    S = 4 * q
    half_S = 2 * q
    quarter_S = q
    three_q = 3 * q
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0);\n'
        '\\coordinate (P) at (1.5,0);\n'
        '\\coordinate (M) at (3,0);\n'
        '\\coordinate (Q) at (4.5,0);\n'
        '\\coordinate (B) at (6,0);\n'
        '\\draw[line width=1pt] (A)--(B);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (P) circle (1.2pt) node[above] {$P$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (Q) circle (1.2pt) node[above] {$Q$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Trên một đoạn vỉa hè thẳng $AB$ dài $%d\\text{ m}$, người ta trồng các trụ đèn chiếu sáng tại hai đầu $A, B$, trụ $M$ ở trung điểm của $AB$, và hai trụ $P, Q$ lần lượt là trung điểm của các đoạn $AM, MB$ (như hình vẽ).\\\n%s' % (S, tikz))
    pair1 = (
        ('\\True Khoảng cách giữa hai trụ đèn liên tiếp trên đoạn $AB$ đều bằng nhau và bằng $%d\\text{ m}$' % quarter_S,
         'Đúng. Vì $M$ là trung điểm $AB$ nên $AM = MB = %d\\text{ m}$. Tiếp tục lấy trung điểm $P, Q$ của $AM, MB$ nên $AP = PM = MQ = QB = \\dfrac{%d}{2} = %d\\text{ (m)}$.' % (half_S, half_S, quarter_S)),
        ('Khoảng cách từ trụ $A$ đến trụ $P$ là $%d\\text{ m}$' % half_S,
         'Sai. $P$ là trung điểm của $AM$ nên $AP = \\dfrac{%d}{2} = %d\\text{ m}$.' % (half_S, quarter_S)),
    )
    pair2 = (
        ('\\True Trụ $M$ là trung điểm của đoạn thẳng $PQ$ và khoảng cách giữa hai trụ $P, Q$ bằng $%d\\text{ m}$' % half_S,
         'Đúng. Ta có $PM = MQ = %d\\text{ m}$ và $M$ nằm giữa $P, Q$ nên $M$ là trung điểm của $PQ$, với $PQ = %d + %d = %d\\text{ (m)}$.' % (quarter_S, quarter_S, quarter_S, half_S)),
        ('Khoảng cách giữa hai trụ $P$ và $Q$ bằng $%d\\text{ m}$' % quarter_S,
         'Sai. $PQ = PM + MQ = %d + %d = %d\\text{ (m)}$.' % (quarter_S, quarter_S, half_S)),
    )
    pair3 = (
        ('\\True Khoảng cách từ trụ $A$ đến trụ $Q$ bằng $%d\\text{ m}$' % three_q,
         'Đúng. Ta có $AQ = AP + PM + MQ = %d + %d + %d = %d\\text{ (m)}$ (hoặc $AB - QB = %d - %d = %d\\text{ m}$).' % (quarter_S, quarter_S, quarter_S, three_q, S, quarter_S, three_q)),
        ('Trụ $M$ cách đầu $B$ một khoảng lớn hơn khoảng cách giữa hai trụ $P$ và $Q$' % (),
         'Sai. Ta có $MB = %d\\text{ m}$ và $PQ = %d\\text{ m}$ nên hai khoảng cách này bằng nhau.' % (half_S, half_S)),
    )
    pair4 = (
        ('\\True Nếu cắm thêm một trụ đèn ở chính giữa đoạn $PQ$ thì trụ mới này sẽ trùng với vị trí trụ $M$' % (),
         'Đúng. Do $M$ là trung điểm của $PQ$ và mỗi đoạn thẳng chỉ có duy nhất một trung điểm nên trụ mới trùng với $M$.' % ()),
        ('Trên hình vẽ, tổng số đoạn thẳng có độ dài bằng $%d\\text{ m}$ tạo bởi năm điểm $A, P, M, Q, B$ là $2$ đoạn' % half_S,
         'Sai. Có $3$ đoạn thẳng dài $%d\\text{ m}$ là $AM, PQ$ và $MB$.' % half_S),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
