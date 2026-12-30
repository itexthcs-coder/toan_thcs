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

def bt_dang7_p2_b5_c9_ds6(self):
    target_s = random.choice([5, 6, 7, 8, 9])
    pairs_s = [(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == target_s]
    n_pairs = len(pairs_s)
    noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối $6$ mặt (phân biệt con thứ nhất và con thứ hai) rồi xét tổng và tích số chấm trên hai mặt.'
    p1 = (
        ('\\True Tổng số chấm trên hai con xúc xắc chỉ có thể nhận $11$ giá trị nguyên từ $2$ đến $12$',
         'Đúng. Giá trị nhỏ nhất là $1+1=2$, lớn nhất là $6+6=12$, gồm $11$ số nguyên.'),
        ('Tổng số chấm trên hai con xúc xắc có thể bằng $1$',
         'Sai. Mỗi mặt có ít nhất $1$ chấm nên tổng nhỏ nhất bằng $2$.'),
    )
    p2 = (
        ('\\True Có đúng $%d$ cặp kết quả $(a; b)$ sao cho tổng số chấm bằng $%d$' % (n_pairs, target_s),
         'Đúng. Các cặp $(a; b)$ có tổng bằng $%d$ là: %s (gồm $%d$ cặp).' % (target_s, ', '.join('$(%d; %d)$' % pr for pr in pairs_s), n_pairs)),
        ('Có đúng $%d$ cặp kết quả $(a; b)$ sao cho tổng số chấm bằng $%d$' % (n_pairs + 2, target_s),
         'Sai. Đếm đủ chỉ có $%d$ cặp.' % n_pairs),
    )
    p3 = (
        ('\\True Nếu quy ước hai mặt $(a; b)$ tạo thành cặp có thứ tự thì có tất cả $36$ kết quả có thể xảy ra',
         'Đúng. Mỗi con xúc xắc có $6$ mặt, nên số cặp $(a; b)$ là $6 \\cdot 6 = 36$.'),
        ('Tổng số chấm trên hai con xúc xắc là số lẻ luôn luôn không thể xảy ra',
         'Sai. Ví dụ cặp $(1; 2)$ có tổng bằng $3$ là số lẻ.'),
    )
    p4 = (
        ('\\True Sự kiện ``Tích số chấm bằng $11$\'\' không bao giờ xảy ra',
         'Đúng. $11$ là số nguyên tố lớn hơn $6$ nên không viết được thành tích hai số từ $1$ đến $6$.'),
        ('Tích số chấm trên hai con xúc xắc có thể đạt tới $40$',
         'Sai. Tích lớn nhất chỉ là $6 \\cdot 6 = 36$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
