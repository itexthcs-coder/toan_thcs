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

def bt_dang2_p2_b5_c9_ds6(self):
    rolled = random.randint(1, 6)
    primes = {2, 3, 5}
    composites = {4, 6}
    divs6 = {1, 2, 3, 6}
    noidungcauhoi = 'Gieo một con xúc xắc cân đối $6$ mặt và quan sát số chấm ở mặt trên cùng.'
    p1 = (
        ('\\True Tập hợp các kết quả có thể để sự kiện ``Số chấm xuất hiện là số nguyên tố\'\' xảy ra là $\\{2; 3; 5\\}$',
         'Đúng. Trong $\\{1; 2; 3; 4; 5; 6\\}$, các số nguyên tố là $2; 3; 5$ ($1$ không là số nguyên tố).'),
        ('Tập hợp các kết quả có thể để sự kiện ``Số chấm xuất hiện là số nguyên tố\'\' xảy ra là $\\{1; 2; 3; 5\\}$',
         'Sai. Số $1$ không phải là số nguyên tố nên tập đúng là $\\{2; 3; 5\\}$.'),
    )
    p2 = (
        ('\\True Tập hợp các kết quả có thể để sự kiện ``Số chấm xuất hiện là hợp số\'\' xảy ra là $\\{4; 6\\}$',
         'Đúng. Chỉ có $4$ và $6$ là hợp số trong các mặt của xúc xắc.'),
        ('Trong các mặt của con xúc xắc có $3$ kết quả là hợp số',
         'Sai. Chỉ có $2$ kết quả là hợp số ($4$ và $6$).'),
    )
    is_d6 = rolled in divs6
    p3 = (
        ('\\True Nếu số chấm xuất hiện là $%d$ thì sự kiện ``Số chấm là ước của $6$\'\' %s' % (rolled, 'xảy ra' if is_d6 else 'không xảy ra'),
         'Đúng. Các ước của $6$ từ $1$ đến $6$ là $\\{1; 2; 3; 6\\}$; $%d$ %s tập này.' % (rolled, 'thuộc' if is_d6 else 'không thuộc')),
        ('Nếu số chấm xuất hiện là $%d$ thì sự kiện ``Số chấm là ước của $6$\'\' %s' % (rolled, 'không xảy ra' if is_d6 else 'xảy ra'),
         'Sai. Vì $%d$ %s tập ước $\\{1; 2; 3; 6\\}$.' % (rolled, 'là' if is_d6 else 'không phải là')),
    )
    p4 = (
        ('\\True Sự kiện ``Số chấm xuất hiện nhỏ hơn hoặc bằng $6$\'\' luôn xảy ra trong mọi lần gieo',
         'Đúng. Mọi mặt của xúc xắc đều có số chấm từ $1$ đến $6$.'),
        ('Sự kiện ``Số chấm xuất hiện là bội của $7$\'\' có $1$ kết quả có thể xảy ra',
         'Sai. Không có mặt nào là bội của $7$ nên sự kiện này không thể xảy ra.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
