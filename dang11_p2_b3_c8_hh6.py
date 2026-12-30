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
def bt_dang11_p2_b3_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10])
    num_seg = int(sp.binomial(n, 2))
    num_rays = 2 * n
    num_seg_after = int(sp.binomial(n + 1, 2))
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy $n$ điểm phân biệt ($n \\ge 2$). Biết rằng có tất cả $%d$ đoạn thẳng có hai đầu mút là hai trong $n$ điểm đã cho.' % num_seg)
    pair1 = (
        ('\\True Số điểm $n$ đã lấy trên đường thẳng $xy$ là $n = %d$' % n,
         'Đúng. Số đoạn thẳng nối hai trong $n$ điểm là $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d = %d \\cdot %d \\Rightarrow n = %d$.' % (num_seg, 2 * num_seg, n, n - 1, n)),
        ('Số điểm $n$ đã lấy trên đường thẳng $xy$ là $n = %d$' % (n + 1),
         'Sai. Nếu $n = %d$ thì số đoạn thẳng phải là $\\dfrac{%d \\cdot %d}{2} = %d \\ne %d$.' % (n + 1, n + 1, n, num_seg_after, num_seg)),
    )
    pair2 = (
        ('\\True Tổng số tia phân biệt trên đường thẳng $xy$ có gốc là một trong $n$ điểm đã cho bằng $%d$ tia' % num_rays,
         'Đúng. Với $n = %d$ điểm trên đường thẳng $xy$, mỗi điểm tạo thành $2$ tia đối nhau phân biệt nên tổng số tia là $2 \\cdot %d = %d$ (tia).' % (n, n, num_rays)),
        ('Tổng số tia phân biệt trên đường thẳng $xy$ có gốc là một trong $n$ điểm đã cho bằng số đoạn thẳng đã tạo thành' % (),
         'Sai. Tổng số tia phân biệt là $2 \\cdot %d = %d$, khác với số đoạn thẳng là $%d$.' % (n, num_rays, num_seg)),
    )
    pair3 = (
        ('\\True Nếu lấy thêm $1$ điểm phân biệt nữa nằm trên đường thẳng $xy$ (khác $n$ điểm ban đầu) thì số đoạn thẳng tăng thêm đúng $%d$ đoạn thẳng' % n,
         'Đúng. Điểm mới nối với $%d$ điểm ban đầu tạo thêm đúng $%d$ đoạn thẳng mới (nên tổng số đoạn tăng từ $%d$ lên $%d$).' % (n, n, num_seg, num_seg_after)),
        ('Nếu lấy thêm $1$ điểm phân biệt nữa nằm trên đường thẳng $xy$ thì số đoạn thẳng tăng thêm $%d$ đoạn thẳng' % (n + 1),
         'Sai. Điểm mới chỉ nối với $%d$ điểm sẵn có nên số đoạn thẳng tăng thêm đúng $%d$ đoạn thẳng.' % (n, n)),
    )
    pair4 = (
        ('\\True Số đoạn thẳng nhiều hơn số tia phân biệt trên $xy$ (gốc tại $n$ điểm đó) là $%d$' % (num_seg - num_rays),
         'Đúng. Hiệu giữa số đoạn thẳng và số tia là: $%d - %d = %d$.' % (num_seg, num_rays, num_seg - num_rays)),
        ('Trong $n$ điểm đó, hai điểm đầu mút ngoài cùng tạo thành đoạn thẳng không chứa điểm nào khác trong $n - 2$ điểm còn lại' % (),
         'Sai. Tất cả $n - 2$ điểm còn lại đều nằm giữa hai điểm ngoài cùng nên đều thuộc đoạn thẳng nối hai điểm ngoài cùng đó.' % ()),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
