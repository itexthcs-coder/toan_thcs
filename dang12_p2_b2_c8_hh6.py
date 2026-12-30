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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang12_p2_b2_c8_hh6(self):
    n = random.choice([5, 6, 7, 8])
    mid_cnt = n - 2
    same_side = n - 1
    pair = random.choice([('x', 'y'), ('a', 'b'), ('m', 'n')])
    lx, ly = pair
    noidungcauhoi = ('Trên đường thẳng $%s%s$ lấy $%d$ điểm phân biệt $M_1, M_2, \\ldots, M_%d$ theo thứ tự đó từ phía $%s$ sang phía $%s$.' % (lx, ly, n, n, lx, ly))
    pair1 = (
        ('\\True Có đúng $%d$ điểm trong $%d$ điểm đã cho nằm cùng phía đối với điểm $M_1$ (không kể $M_1$)' % (same_side, n),
         'Đúng. Tất cả $%d$ điểm $M_2, M_3, \\ldots, M_%d$ đều nằm về phía $%s$ so với $M_1$, tức là cùng phía đối với $M_1$.' % (same_side, n, ly)),
        ('Chỉ có điểm $M_2$ nằm cùng phía với $M_3$ đối với điểm $M_1$' % (),
         'Sai. Tất cả $%d$ điểm $M_2, M_3, \\ldots, M_%d$ đều nằm cùng phía đối với $M_1$.' % (same_side, n)),
    )
    pair2 = (
        ('\\True Đối với điểm $M_2$, hai điểm $M_1$ và $M_%d$ nằm khác phía nhau' % n,
         'Đúng. Điểm $M_2$ nằm giữa $M_1$ và $M_%d$, nên $M_1$ và $M_%d$ nằm khác phía đối với $M_2$.' % (n, n)),
        ('Đối với điểm $M_2$, tất cả các điểm $M_1, M_3, \\ldots, M_%d$ đều nằm cùng một phía' % n,
         'Sai. Điểm $M_1$ nằm về phía $%s$ của $M_2$, còn $M_3, \\ldots, M_%d$ nằm về phía $%s$ của $M_2$.' % (lx, n, ly)),
    )
    pair3 = (
        ('\\True Có đúng $%d$ điểm trong các điểm trên mà đối với mỗi điểm đó, hai điểm $M_1$ và $M_%d$ nằm khác phía' % (mid_cnt, n),
         'Đúng. Điều kiện $M_1$ và $M_%d$ nằm khác phía đối với điểm $M_i$ tương đương với $M_i$ nằm giữa $M_1$ và $M_%d$, tức là $M_i \\in \\{M_2, \\ldots, M_%d\\}$, gồm $%d$ điểm.' % (n, n, n - 1, mid_cnt)),
        ('Hai tia $M_1%s$ và $M_%d%s$ là hai tia đối nhau' % (lx, n, ly),
         'Sai. Hai tia $M_1%s$ và $M_%d%s$ không chung gốc ($M_1 \\ne M_%d$) nên không phải hai tia đối nhau.' % (lx, n, ly, n)),
    )
    pair4 = (
        ('\\True Tia $M_%d%s$ chứa toàn bộ $%d$ điểm $M_1, M_2, \\ldots, M_%d$' % (n, lx, n, n),
         'Đúng. Tia $M_%d%s$ bắt đầu từ $M_%d$ đi về phía $%s$, nên đi qua tất cả các điểm $M_1, M_2, \\ldots, M_%d$.' % (n, lx, n, lx, n)),
        ('Tia $M_1M_2$ và tia $M_2M_3$ trùng nhau' % (),
         'Sai. Hai tia này có hai gốc khác nhau ($M_1 \\ne M_2$) nên không thể trùng nhau.'),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
