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


def bt_dang8_p2_b4_c8_hh6(self):
    pts = random.sample(['M', 'N', 'K', 'A', 'B'], 3)
    pM, pN, pK = pts
    om = random.choice([3, 4, 5, 6])
    on = om + random.choice([2, 4, 6])
    mn = om + on
    km = Decimal(str(mn)) / Decimal('2')
    ok = Decimal(str(on)) - km
    s_km = _fmt_dec(km)
    s_ok = _fmt_dec(ok)
    noidungcauhoi = ('Cho điểm $%s$ nằm trên tia $Om$ sao cho $O%s = %d\\text{ cm}$. Gọi $%s$ là điểm trên tia đối của tia $Om$ và cách $O$ một khoảng bằng $%d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$.' % (pM, pM, om, pN, on, pK, pM, pN))
    pair1 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pN, mn),
         'Đúng. Vì $%s$ và $%s$ nằm trên hai tia đối nhau gốc $O$ nên $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ (cm)}$.' % (pM, pN, pM, pN, pM, pN, pM, pN, om, on, mn)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pM, pN, on - om),
         'Sai. $%s$ và $%s$ nằm trên hai tia đối nhau gốc $O$ nên phải lấy tổng $O%s + O%s = %d + %d = %d\\text{ cm}$.' % (pM, pN, pM, pN, om, on, mn)),
    )
    pair2 = (
        ('\\True Độ dài đoạn thẳng $%s%s$ bằng $%s\\text{ cm}$' % (pM, pK, s_km),
         'Đúng. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.' % (pK, pM, pN, pM, pK, pK, pN, mn, s_km)),
        ('Độ dài đoạn thẳng $%s%s$ bằng $%d\\text{ cm}$' % (pK, pN, mn),
         'Sai. Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%s%s}{2} = %s\\text{ cm}$.' % (pK, pM, pN, pK, pN, pM, pN, s_km)),
    )
    pair3 = (
        ('\\True Điểm $%s$ thuộc tia $O%s$ (tia đối của tia $Om$)' % (pK, pN),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$ mà $%s%s = %s\\text{ cm} < %d\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, tức là $%s$ thuộc tia $O%s$.' % (pK, pM, pN, pK, pN, s_km, on, pN, pK, pN, pK, pN)),
        ('Điểm $%s$ thuộc tia $O%s$ (tức là tia $Om$)' % (pK, pM),
         'Sai. Vì $%s%s = %s\\text{ cm} > %d\\text{ cm} = O%s$ nên $O$ nằm giữa $%s$ và $%s$, do đó $%s$ không thể thuộc tia $O%s$ mà phải thuộc tia $O%s$.' % (pM, pK, s_km, om, pM, pM, pK, pK, pM, pN)),
    )
    pair4 = (
        ('\\True Độ dài đoạn thẳng $O%s$ bằng $%s\\text{ cm}$' % (pK, s_ok),
         'Đúng. Vì $%s$ nằm giữa $O$ và $%s$ nên $O%s = O%s - %s%s = %d - %s = %s\\text{ (cm)}$.' % (pK, pN, pK, pN, pK, pN, on, s_km, s_ok)),
        ('Độ dài đoạn thẳng $O%s$ bằng $%s\\text{ cm}$' % (pK, s_km),
         'Sai. $%s$ là trung điểm của $%s%s$ chứ không trùng $%s$ hay $%s$; ta có $O%s = O%s - %s%s = %s\\text{ cm}$.' % (pK, pM, pN, pM, pN, pK, pN, pK, pN, s_ok)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
