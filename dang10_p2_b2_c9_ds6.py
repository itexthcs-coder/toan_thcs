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


def bt_dang10_p2_b2_c9_ds6(self):
    primes_set = {2, 3, 5, 7, 11, 13, 17, 19, 23}
    squares_set = {1, 4, 9, 16, 25}
    pool = list(range(2, 26))
    raw = random.sample(pool, 12)
    ps = sorted([v for v in raw if v in primes_set])
    sqs = sorted([v for v in raw if v in squares_set])
    evens = sorted([v for v in raw if v % 2 == 0])
    while len(ps) < 2 or len(sqs) < 2 or len(evens) < 3:
        raw = random.sample(pool, 12)
        ps = sorted([v for v in raw if v in primes_set])
        sqs = sorted([v for v in raw if v in squares_set])
        evens = sorted([v for v in raw if v % 2 == 0])
    np_cnt, nsq_cnt, nev_cnt = len(ps), len(sqs), len(evens)
    raw_txt = '; '.join('$%d$' % x for x in raw)
    noidungcauhoi = (
        'Cho tập hợp gồm $12$ số tự nhiên:\\\\\n%s.\\\\\n'
        'Lập bảng thống kê đếm số lượng các số thỏa mãn từng tính chất: ``Số nguyên tố\'\', ``Số chính phương\'\' (bình phương của một số tự nhiên) và ``Số chẵn\'\'. '
        'Xét tính đúng sai của các khẳng định sau:'
    ) % raw_txt
    p1 = (
        ('\\True Cột ``Số nguyên tố\'\' có số lượng bằng $%d$' % np_cnt,
         'Đúng. Các số nguyên tố trong tập trên là $%s$, gồm $%d$ số.' % (', '.join(str(x) for x in ps), np_cnt)),
        ('Cột ``Số nguyên tố\'\' có số lượng bằng $%d$' % (np_cnt + 1),
         'Sai. Chỉ có $%d$ số nguyên tố là $%s$.' % (np_cnt, ', '.join(str(x) for x in ps))),
    )
    p2 = (
        ('\\True Cột ``Số chính phương\'\' có số lượng bằng $%d$' % nsq_cnt,
         'Đúng. Các số chính phương trong tập trên là $%s$, gồm $%d$ số.' % (', '.join(str(x) for x in sqs), nsq_cnt)),
        ('Không có số chính phương nào trong $12$ số đã cho',
         'Sai. Trong tập trên có $%d$ số chính phương là $%s$.' % (nsq_cnt, ', '.join(str(x) for x in sqs))),
    )
    p3 = (
        ('\\True Số lượng ``Số chẵn\'\' trong tập trên bằng $%d$' % nev_cnt,
         'Đúng. Các số chẵn là $%s$, gồm $%d$ số.' % (', '.join(str(x) for x in evens), nev_cnt)),
        ('Số lượng ``Số lẻ\'\' trong tập trên bằng $%d$' % nev_cnt if nev_cnt != 6 else 'Số lượng ``Số lẻ\'\' trong tập trên bằng $8$',
         'Sai. Có $12 - %d = %d$ số lẻ.' % (nev_cnt, 12 - nev_cnt)),
    )
    common_p_sq = set(ps) & set(sqs)
    p4 = (
        ('\\True Tổng các số lượng trong ba cột thống kê không nhất thiết bằng $12$ vì có số vừa thuộc tính chất này vừa thuộc tính chất khác' if len(set(ps) & set(evens)) + len(set(sqs) & set(evens)) > 0 else '\\True Không có số nào vừa là số nguyên tố vừa là số chính phương trong bảng trên',
         'Đúng. Trong các tính chất trên, một số (ví dụ số $2$ hoặc số $4, 16$) có thể đồng thời thỏa mãn hai tính chất; riêng số nguyên tố và số chính phương không bao giờ giao nhau.' if len(set(ps) & set(evens)) + len(set(sqs) & set(evens)) > 0 else 'Đúng. Tập số nguyên tố và tập số chính phương rời nhau nên không có phần tử chung.'),
        ('Tổng số lượng của ba cột ``Số nguyên tố\'\', ``Số chính phương\'\', ``Số chẵn\'\' bắt buộc phải luôn bằng đúng $12$',
         'Sai. Ba tính chất này có thể chồng chéo (ví dụ $2$ vừa chẵn vừa nguyên tố, $4$ vừa chẵn vừa chính phương) hoặc bỏ sót hợp số lẻ không chính phương nên tổng không bắt buộc bằng $12$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
