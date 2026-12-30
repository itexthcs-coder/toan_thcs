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
def bt_dang6_p3_b6_c9_ds6(self):
    primes_set = {2, 3, 5, 7, 11}
    while True:
        n = random.choice([80, 100, 200])
        weights = [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]
        cnts = [max(1, round(n * w / 36.0) + random.randint(-1, 1)) for w in weights]
        cnts[5] += (n - sum(cnts))
        if min(cnts) >= 1 and sum(cnts) == n:
            mode = random.choice([1, 2])
            if mode == 1:
                cond_txt = 'Tổng số chấm là số nguyên tố lớn hơn $4$'
                targets = [5, 7, 11]
            else:
                cond_txt = 'Tổng số chấm chia hết cho $3$ hoặc bằng $11$'
                targets = [3, 6, 9, 11, 12]
            k = sum(cnts[s - 2] for s in targets)
            dec = Decimal(k) / Decimal(n)
            kq_str = _fmt_dec(dec)
            sd = format(dec.normalize(), 'f')
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
                break
    hdr_s = ' & '.join('$%d$' % s for s in range(2, 13))
    cnt_s = ' & '.join('$%d$' % c for c in cnts)
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|c|c|c|c|c|}\n'
        '\\hline\nTổng & %s \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (hdr_s, cnt_s)
    terms = ' + '.join(str(cnts[s - 2]) for s in targets)
    noidungcauhoi = (
        'Gieo đồng thời hai con xúc xắc cân đối $%d$ lần và ghi bảng số lần theo tổng số chấm:\\\\\n%s\n'
        'Tính xác suất thực nghiệm (dạng số thập phân dùng dấu phẩy) của sự kiện “%s”.'
    ) % (n, tbl, cond_txt)
    loigiai = (
        'Các tổng thỏa mãn điều kiện gồm $%s$.\\\\\n'
        'Tổng số lần tương ứng là: $%s = %d$ (lần).\\\\\n'
        'Xác suất thực nghiệm cần tìm là: $\\dfrac{%d}{%d} = %s$.'
    ) % ('; '.join(str(t) for t in targets), terms, k, k, n, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
