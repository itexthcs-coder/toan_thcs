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


def bt_dang6_p2_b1_c9_ds6(self):
    n_tot = random.choice([40, 45, 50])
    f1 = random.randint(10, 14)
    f2 = random.randint(9, 13)
    f3 = random.randint(7, 11)
    f4 = random.randint(4, 7)
    f5 = n_tot - (f1 + f2 + f3 + f4)
    while f5 <= 1:
        f1 -= 1
        f5 = n_tot - (f1 + f2 + f3 + f4)
    err = random.choice([1, 2, -2])
    f5_bad = max(1, f5 + err)
    if f5_bad == f5:
        f5_bad = f5 + 1
    s_bad = f1 + f2 + f3 + f4 + f5_bad
    noidungcauhoi = (
        'Khi thống kê số lỗi sai của $%d$ bài kiểm tra toán (mỗi bài thuộc đúng một mức từ $0$ đến $4$ lỗi), ta thu được bảng thống kê dưới đây:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\n'
        'Số lỗi & $0$ & $1$ & $2$ & $3$ & $4$ \\\\\n'
        '\\hline\n'
        'Số bài & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % (n_tot, f1, f2, f3, f4, f5_bad)
    p1 = (
        ('\\True Tổng số bài ghi trong bảng thống kê là $%d$ bài' % s_bad,
         'Đúng. Tổng các số ở hàng Số bài là: $%d + %d + %d + %d + %d = %d$.' % (f1, f2, f3, f4, f5_bad, s_bad)),
        ('Tổng số bài ghi trong bảng thống kê đúng bằng $%d$ bài' % n_tot,
         'Sai. Tổng ở hàng Số bài bằng $%d \\neq %d$.' % (s_bad, n_tot)),
    )
    p2 = (
        ('\\True Bảng thống kê trên có điểm không hợp lí vì tổng số bài trong bảng khác với $%d$' % n_tot,
         'Đúng. Đã khảo sát $%d$ bài nhưng tổng số bài trong bảng là $%d$ (chênh lệch $%d$ bài).' % (n_tot, s_bad, abs(s_bad - n_tot))),
        ('Bảng thống kê trên hoàn toàn hợp lí và chính xác',
         'Sai. Tổng số bài trong bảng là $%d$, mâu thuẫn với số bài ban đầu là $%d$.' % (s_bad, n_tot)),
    )
    p3 = (
        ('\\True Nếu chỉ sửa duy nhất ô số bài ứng với $4$ lỗi cho đúng tổng $%d$ thì ô đó phải là $%d$ bài' % (n_tot, f5),
         'Đúng. $%d - (%d + %d + %d + %d) = %d$.' % (n_tot, f1, f2, f3, f4, f5)),
        ('Nếu sửa ô ứng với $4$ lỗi cho hợp lí thì giá trị mới phải là $%d$ bài' % (f5 + 3),
         'Sai. Giá trị đúng phải là $%d$.' % f5),
    )
    p4 = (
        ('\\True Số bài có ít nhất $2$ lỗi ghi trong bảng là $%d$ bài' % (f3 + f4 + f5_bad),
         'Đúng. Số bài có $2, 3, 4$ lỗi trong bảng cộng lại là $%d + %d + %d = %d$.' % (f3, f4, f5_bad, f3 + f4 + f5_bad)),
        ('Tất cả các ô trong hàng "Số bài" đều âm hoặc thập phân nên đều sai kiểu dữ liệu',
         'Sai. Cả năm số liệu đều là số tự nhiên đúng kiểu đếm, chỉ bị sai về tổng.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
