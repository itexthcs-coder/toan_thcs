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


def bt_dang17_p2_b4_c8_hh6(self):
    # Real-world 2: Gap doi soi day lien tiep (HD2 + H.8.36 + Bai 8.18b SGK)
    k = random.choice([2, 3, 4, 5])
    seg4 = k * 10  # divisible so div by 4 is nice
    L = seg4 * 4   # 80, 120, 160, 200 cm
    half_L = L // 2
    quarter_L = L // 4
    three_q = 3 * quarter_L
    L_m = _fmt_dec(Decimal(str(L)) / Decimal('100'))
    noidungcauhoi = ('Một sợi dây thừng thẳng dài $%d\\text{ cm}$. Bạn Lan gập đôi sợi dây lại để hai đầu dây trùng nhau và đánh dấu điểm $A$ là chỗ bị gập. Sau đó, bạn Lan tiếp tục gập đôi nửa sợi dây từ một đầu dây tới điểm $A$ để đánh dấu thêm điểm $B$.' % L)
    pair1 = (
        ('\\True Điểm $A$ là trung điểm của sợi dây và cách mỗi đầu sợi dây một khoảng $%d\\text{ cm}$' % half_L,
         'Đúng. Khi gập đôi sợi dây để hai đầu trùng nhau, chỗ gập $A$ chia sợi dây thành hai phần bằng nhau nên $A$ là trung điểm, cách mỗi đầu $\\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (L, half_L)),
        ('Khoảng cách từ điểm $A$ tới mỗi đầu sợi dây bằng $%d\\text{ cm}$' % quarter_L,
         'Sai. Khoảng cách từ $A$ đến mỗi đầu sợi dây là $\\dfrac{%d}{2} = %d\\text{ cm}$.' % (L, half_L)),
    )
    pair2 = (
        ('\\True Điểm $B$ cách đầu dây gần nó nhất một khoảng bằng $%d\\text{ cm}$' % quarter_L,
         'Đúng. Nửa sợi dây dài $%d\\text{ cm}$, gập đôi tiếp nên điểm $B$ là trung điểm của nửa sợi dây đó, cách đầu dây gần nó $\\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (half_L, half_L, quarter_L)),
        ('Nếu cắt sợi dây tại hai điểm đánh dấu $A$ và $B$, phần dây dài nhất có độ dài $%d\\text{ cm}$' % three_q,
         'Sai. Khi cắt tại $A$ và $B$, ta được ba đoạn có độ dài $%d\\text{ cm}, %d\\text{ cm}$ và $%d\\text{ cm}$, nên đoạn dài nhất dài $%d\\text{ cm}$.' % (quarter_L, quarter_L, half_L, half_L)),
    )
    pair3 = (
        ('\\True Khoảng cách từ điểm $B$ đến đầu dây xa nó nhất bằng $%d\\text{ cm}$' % three_q,
         'Đúng. Khoảng cách từ $B$ đến đầu dây xa nhất là $%d - %d = %d\\text{ (cm)}$.' % (L, quarter_L, three_q)),
        ('Tổng độ dài sợi dây ban đầu bằng $%s\\text{ m}$' % _fmt_dec(Decimal(str(L)) / Decimal('10')),
         'Sai. Đổi $%d\\text{ cm} = %s\\text{ m}$.' % (L, L_m)),
    )
    pair4 = (
        ('\\True Cách gập đôi sợi dây vừa đủ dài trùng với một cây gậy thẳng là phương pháp tìm trung điểm của cây gậy đó mà không cần dùng thước đo' % (),
         'Đúng. Theo bài học, lấy sợi dây bằng chiều dài cây gậy rồi gập đôi để hai đầu trùng nhau sẽ xác định được đúng điểm chính giữa của cây gậy.' % ()),
        ('Khoảng cách giữa hai điểm $A$ và $B$ bằng $%d\\text{ cm}$' % half_L,
         'Sai. Điểm $B$ là trung điểm của nửa sợi dây dài $%d\\text{ cm}$ nên $AB = \\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (half_L, half_L, quarter_L)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
