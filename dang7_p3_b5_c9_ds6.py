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
def bt_dang7_p3_b5_c9_ds6(self):
    while True:
        A = sorted(random.sample(range(1, 10), 4))
        B = sorted(random.sample(range(0, 10), 4))
        d = random.choice([3, 4, 5, 6])
        M = random.choice([25, 30, 35, 40, 45, 50])
        nums = [10 * a + b for a in A for b in B]
        fav = [n for n in nums if n > M and n % d == 0]
        ans = len(fav)
        if 2 <= ans <= 10:
            break
    sA = '; '.join(str(x) for x in A)
    sB = '; '.join(str(x) for x in B)
    fav_s = '; '.join(str(x) for x in fav)
    noidungcauhoi = (
        'Cho hai tập hợp chữ số $A = \\{%s\\}$ và $B = \\{%s\\}$. '
        'Chọn ngẫu nhiên một chữ số $a \\in A$ và một chữ số $b \\in B$ để lập số tự nhiên có hai chữ số $\\overline{ab}$. '
        'Có bao nhiêu kết quả thuận lợi cho sự kiện: “Số $\\overline{ab}$ lớn hơn $%d$ và chia hết cho $%d$”?'
    ) % (sA, sB, M, d)
    loigiai = (
        'Các số có hai chữ số $\\overline{ab}$ có thể tạo thành gồm $4 \\cdot 4 = 16$ số.\\\\\n'
        'Lọc các số lớn hơn $%d$ và chia hết cho $%d$ ta được: $%s$.\\\\\n'
        'Vậy có $%d$ kết quả thuận lợi.'
    ) % (M, d, fav_s, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
