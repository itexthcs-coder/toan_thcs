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
def bt_dang3_p3_b6_c9_ds6(self):
    while True:
        n = random.choice([80, 100, 120])
        a_face, b_face = sorted(random.sample(range(1, 7), 2))
        ratio = random.choice([2, 3])
        kb = random.randint(4, 14)
        ka = ratio * kb
        rem = n - (ka + kb)
        others = [random.randint(6, max(7, rem // 3)) for _ in range(3)]
        c4 = rem - sum(others)
        if c4 >= 6:
            break
    cnts = {}
    it = iter(others + [c4])
    for f in range(1, 7):
        if f == a_face:
            cnts[f] = '?'
        elif f == b_face:
            cnts[f] = '?'
        else:
            cnts[f] = next(it)
    row_s = ' & '.join('$%s$' % cnts[f] for f in range(1, 7))
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|c|}\n'
        '\\hline\nSố chấm & $1$ & $2$ & $3$ & $4$ & $5$ & $6$ \\\\\n\\hline\nSố lần & %s \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % row_s
    known_sum = sum(v for v in cnts.values() if isinstance(v, int))
    noidungcauhoi = (
        'Gieo một con xúc xắc cân đối $%d$ lần và ghi lại bảng tần số (còn khuyết số lần xuất hiện của mặt $%d$ và mặt $%d$):\\\\\n%s\n'
        'Biết xác suất thực nghiệm xuất hiện mặt $%d$ gấp $%d$ lần xác suất thực nghiệm xuất hiện mặt $%d$. '
        'Hỏi mặt $%d$ đã xuất hiện bao nhiêu lần?'
    ) % (n, a_face, b_face, tbl, a_face, ratio, b_face, a_face)
    loigiai = (
        'Tổng số lần xuất hiện của hai mặt $%d$ và $%d$ là: $%d - %d = %d$ (lần).\\\\\n'
        'Vì xác suất thực nghiệm của mặt $%d$ gấp $%d$ lần mặt $%d$ (trên cùng tổng số lần gieo) nên số lần xuất hiện mặt $%d$ cũng gấp $%d$ lần số lần xuất hiện mặt $%d$.\\\\\n'
        'Số lần xuất hiện mặt $%d$ là: $%d : (%d + 1) = %d$ (lần).\\\\\n'
        'Vậy số lần xuất hiện mặt $%d$ là: $%d \\cdot %d = %d$ (lần).'
    ) % (
        a_face, b_face, n, known_sum, ka + kb,
        a_face, ratio, b_face, a_face, ratio, b_face,
        b_face, ka + kb, ratio, kb,
        a_face, ratio, kb, ka
    )
    return _p3_wrap(noidungcauhoi, str(ka), loigiai)
