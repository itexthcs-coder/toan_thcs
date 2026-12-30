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
def _count_disjoint_3(seq_list, ch):
    cnt = 0
    i = 0
    n = len(seq_list)
    while i <= n - 3:
        if seq_list[i] == ch and seq_list[i + 1] == ch and seq_list[i + 2] == ch:
            cnt += 1
            i += 3
        else:
            i += 1
    return cnt

def bt_dang10_p3_b5_c9_ds6(self):
    while True:
        N = random.choice([18, 20, 22, 24])
        p = random.choice([3, 4, 5])
        q = random.choice([2, 3, 4])
        if p == q:
            continue
        seq = [random.choice(['S', 'N']) for _ in range(N)]
        cn = _count_disjoint_3(seq, 'N')
        cs = _count_disjoint_3(seq, 'S')
        ans = p * cn - q * cs
        kq_str = str(ans)
        if cn >= 1 and cs >= 1 and -99 <= ans <= 99 and len(kq_str) <= 4:
            break
    seq_str = ' '.join(seq)
    noidungcauhoi = (
        'Tung một đồng xu cân đối liên tiếp $%d$ lần ($S$: sấp, $N$: ngửa) thu được dãy kết quả:\\\\\n'
        '\\centerline{\\texttt{%s}}\n'
        'Quy ước tính điểm từ trái sang phải (các cụm tách biệt, không chồng lấn lên nhau): '
        'mỗi cụm $3$ lần liên tiếp ra mặt Ngửa ($NNN$) được cộng $%d$ điểm; mỗi cụm $3$ lần liên tiếp ra mặt Sấp ($SSS$) bị trừ $%d$ điểm. '
        'Tổng số điểm đạt được sau $%d$ lần tung bằng bao nhiêu?'
    ) % (N, seq_str, p, q, N)
    loigiai = (
        'Đếm từ trái sang phải các cụm $3$ kí tự liên tiếp tách biệt:\\\\\n'
        '- Có $%d$ cụm $NNN$, được cộng $%d \\cdot %d = %d$ điểm.\\\\\n'
        '- Có $%d$ cụm $SSS$, bị trừ $%d \\cdot %d = %d$ điểm.\\\\\n'
        'Tổng số điểm đạt được là: $%d - %d = %d$.'
    ) % (cn, cn, p, p * cn, cs, cs, q, q * cs, p * cn, q * cs, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
