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

def bt_dang6_p2_b5_c9_ds6(self):
    while True:
        a, b = random.randint(1, 6), random.randint(1, 6)
        s = a + b
        p = a * b
        if a != b and s != 7:
            break
    noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối $6$ mặt, quan sát số chấm xuất hiện trên hai con xúc xắc thấy kết quả lần lượt là $%d$ và $%d$. Xét tính đúng sai của các sự kiện sau:' % (a, b)
    even_s = (s % 2 == 0)
    p1 = (
        ('\\True Sự kiện ``Tổng số chấm trên hai con xúc xắc là số chẵn\'\' %s' % ('xảy ra' if even_s else 'không xảy ra'),
         'Đúng. Tổng số chấm là $%d + %d = %d$, là %s.' % (a, b, s, 'số chẵn' if even_s else 'số lẻ')),
        ('Sự kiện ``Tổng số chấm trên hai con xúc xắc là số chẵn\'\' %s' % ('không xảy ra' if even_s else 'xảy ra'),
         'Sai. Tổng số chấm là $%d$, là %s.' % (s, 'số chẵn' if even_s else 'số lẻ')),
    )
    gt7 = (s > 7)
    p2 = (
        ('\\True Sự kiện ``Tổng số chấm trên hai con xúc xắc lớn hơn $7$\'\' %s' % ('xảy ra' if gt7 else 'không xảy ra'),
         'Đúng. Vì tổng $%d$ %s $7$.' % (s, '>' if gt7 else '<')),
        ('Sự kiện ``Tổng số chấm trên hai con xúc xắc lớn hơn $7$\'\' %s' % ('không xảy ra' if gt7 else 'xảy ra'),
         'Sai. Vì tổng $%d$ %s $7$.' % (s, '>' if gt7 else '<')),
    )
    div3 = (p % 3 == 0)
    p3 = (
        ('\\True Sự kiện ``Tích số chấm trên hai con xúc xắc chia hết cho $3$\'\' %s' % ('xảy ra' if div3 else 'không xảy ra'),
         'Đúng. Tích số chấm là $%d \\cdot %d = %d$, %s cho $3$.' % (a, b, p, 'chia hết' if div3 else 'không chia hết')),
        ('Sự kiện ``Tích số chấm trên hai con xúc xắc chia hết cho $3$\'\' %s' % ('không xảy ra' if div3 else 'xảy ra'),
         'Sai. Tích $%d$ %s cho $3$.' % (p, 'chia hết' if div3 else 'không chia hết')),
    )
    diff = abs(a - b)
    p4 = (
        ('\\True Sự kiện ``Hiệu số chấm giữa hai con xúc xắc bằng $%d$\'\' xảy ra' % diff,
         'Đúng. Hiệu số chấm lớn trừ nhỏ là $|%d - %d| = %d$.' % (a, b, diff)),
        ('Sự kiện ``Hai con xúc xắc có số chấm bằng nhau\'\' xảy ra',
         'Sai. Hai mặt là $%d$ và $%d$ nên không bằng nhau.' % (a, b)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
