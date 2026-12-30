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


def bt_dang11_p2_b1_c9_ds6(self):
    n = random.choice([30, 40, 50, 60])
    a = random.randint(10, n // 2 - 2)
    b = n - a
    noidungcauhoi = ('Thực hiện thí nghiệm lấy ngẫu nhiên $%d$ lần một thẻ từ hộp gồm hai loại thẻ $X$ và $Y$ (sau mỗi lần lại bỏ vào hộp). Biết kết quả ghi được thẻ $X$ xuất hiện $%d$ lần.' % (n, a))
    p1 = (
        ('\\True Số lần xuất hiện thẻ $Y$ bằng $%d$ lần' % b,
         'Đúng. Số lần xuất hiện thẻ $Y$ là $%d - %d = %d$.' % (n, a, b)),
        ('Số lần xuất hiện thẻ $Y$ bằng $%d$ lần' % (b + 2),
         'Sai. Tổng số lần là $%d$ nên thẻ $Y$ xuất hiện $%d - %d = %d$ lần.' % (n, n, a, b)),
    )
    p2 = (
        ('\\True Thẻ $Y$ xuất hiện nhiều hơn thẻ $X$ đúng $%d$ lần' % (b - a),
         'Đúng. Vì $a = %d < %d = b$ nên hiệu số là $%d - %d = %d$.' % (a, b, b, a, b - a)),
        ('Thẻ $X$ xuất hiện nhiều hơn thẻ $Y$',
         'Sai. Thẻ $X$ xuất hiện $%d$ lần, ít hơn thẻ $Y$ ($%d$ lần).' % (a, b)),
    )
    p3 = (
        ('\\True Dữ liệu thu được về số lần xuất hiện của thẻ $X$ và $Y$ thuộc loại số liệu',
         'Đúng. Các thông tin $%d$ và $%d$ là các con số đếm được nên là số liệu.' % (a, b)),
        ('Phương pháp thu thập dữ liệu trong bài toán này là thu thập từ nguồn có sẵn',
         'Sai. Việc rút thẻ $%d$ lần và ghi kết quả là phương pháp làm thí nghiệm.' % n),
    )
    p4 = (
        ('\\True Nếu kết quả ghi chép lại ghi thẻ $Y$ xuất hiện $%d$ lần thì dữ liệu đó là không hợp lí' % (b + 5),
         'Đúng. Khi đó tổng số lần là $%d + %d = %d > %d$, mâu thuẫn với $%d$ lần thử.' % (a, b + 5, a + b + 5, n, n)),
        ('Có thể xảy ra trường hợp thẻ $X$ xuất hiện nhiều hơn $%d$ lần trong $%d$ phép thử' % (n, n),
         'Sai. Số lần xuất hiện một biến cố không thể vượt quá tổng số phép thử ($%d$).' % n),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
