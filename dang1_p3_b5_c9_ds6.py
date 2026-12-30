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
def bt_dang1_p3_b5_c9_ds6(self):
    while True:
        vals_a = sorted(random.sample(range(1, 10), random.choice([4, 5])))
        vals_b = sorted(random.sample(range(1, 10), random.choice([4, 5])))
        rep_a = random.choice([2, 3])
        rep_b = random.choice([2, 3])
        d = random.choice([3, 4, 5])
        pairs = [(u, v) for u in vals_a for v in vals_b]
        M = len(pairs)
        fav = [(u, v) for u, v in pairs if (u + v) % d == 0]
        K = len(fav)
        ans = M - K
        if 1 <= K < M and 1 <= ans <= 9999:
            break
    sa = '; '.join(str(x) for x in vals_a)
    sb = '; '.join(str(x) for x in vals_b)
    tot_a = rep_a * len(vals_a)
    tot_b = rep_b * len(vals_b)
    fav_s = ', '.join('(%d; %d)' % (u, v) for u, v in fav)
    noidungcauhoi = (
        'Hộp thứ nhất chứa $%d$ tấm thẻ ghi các số $%s$ (mỗi số có đúng $%d$ tấm thẻ giống nhau). '
        'Hộp thứ hai chứa $%d$ tấm thẻ ghi các số $%s$ (mỗi số có đúng $%d$ tấm thẻ giống nhau). '
        'Rút ngẫu nhiên $1$ thẻ từ hộp thứ nhất (được số $u$) và $1$ thẻ từ hộp thứ hai (được số $v$) để tạo cặp $(u; v)$. '
        'Gọi $M$ là số kết quả có thể phân biệt $(u; v)$ và $K$ là số kết quả thuận lợi cho sự kiện “Tổng $u + v$ chia hết cho $%d$”. '
        'Tính $M - K$ (tức số kết quả phân biệt để sự kiện trên không xảy ra).'
    ) % (tot_a, sa, rep_a, tot_b, sb, rep_b, d)
    loigiai = (
        'Hộp thứ nhất cho $%d$ giá trị $u$ phân biệt là $%s$; hộp thứ hai cho $%d$ giá trị $v$ phân biệt là $%s$.\\\\\n'
        'Số kết quả có thể phân biệt cho cặp $(u; v)$ là $M = %d \\cdot %d = %d$.\\\\\n'
        'Các cặp $(u; v)$ thỏa mãn $u + v$ chia hết cho $%d$ là: %s (có $K = %d$ cặp).\\\\\n'
        'Vậy $M - K = %d - %d = %d$.'
    ) % (len(vals_a), sa, len(vals_b), sb, len(vals_a), len(vals_b), M, d, fav_s, K, M, K, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
