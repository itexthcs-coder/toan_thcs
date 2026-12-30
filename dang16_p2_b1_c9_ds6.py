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


def bt_dang16_p2_b1_c9_ds6(self):
    days = ['Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu']
    weathers = ['Nắng ráo', 'Có mây, không mưa', 'Nhiều mây, mưa rào', 'Nắng ráo', 'Có mây, mưa dông']
    low_t = [random.randint(21, 24) for _ in range(5)]
    high_t = [low_t[i] + random.randint(4, 8) for i in range(5)]
    no_rain_cnt = 3
    mx_h = max(high_t)
    mn_l = min(low_t)
    rows_tex = '\\\\\n\\hline\n'.join(['%s & %s & $%d$ & $%d$' % (days[i], weathers[i], low_t[i], high_t[i]) for i in range(5)])
    noidungcauhoi = (
        'Bảng dự báo thời tiết $5$ ngày tới của một địa phương được ghi lại như sau:\\\\\n'
        '\\begin{center}\n'
        '\\begin{tabular}{|l|l|c|c|}\n'
        '\\hline\n'
        'Ngày & Thời tiết & Nhiệt độ thấp nhất ($^\\circ\\text{C}$) & Nhiệt độ cao nhất ($^\\circ\\text{C}$) \\\\\n'
        '\\hline\n'
        '%s \\\\\n'
        '\\hline\n'
        '\\end{tabular}\n'
        '\\end{center}'
    ) % rows_tex
    p1 = (
        ('\\True Các thông tin ở cột "Ngày" và cột "Thời tiết" là dữ liệu không phải là số',
         'Đúng. Các cột này ghi bằng chữ (tên thứ và tình trạng thời tiết) nên không phải là số liệu.'),
        ('Cột "Nhiệt độ cao nhất" là dữ liệu không phải là số',
         'Sai. Nhiệt độ cao nhất ghi bằng các số ($%s$) nên là số liệu.' % (', '.join(str(x) for x in high_t))),
    )
    p2 = (
        ('\\True Trong $5$ ngày trên có đúng $%d$ ngày được dự báo không mưa' % no_rain_cnt,
         'Đúng. Ba ngày không mưa là Thứ Hai, Thứ Ba và Thứ Năm.'),
        ('Trong $5$ ngày trên có đúng $4$ ngày được dự báo có mưa',
         'Sai. Chỉ có $2$ ngày có mưa (Thứ Tư và Thứ Sáu), $3$ ngày không mưa.'),
    )
    p3 = (
        ('\\True Nhiệt độ cao nhất trong $5$ ngày đạt $%d^\\circ\\text{C}$ và thấp nhất là $%d^\\circ\\text{C}$' % (mx_h, mn_l),
         'Đúng. Giá trị lớn nhất ở cột nhiệt độ cao nhất là $%d^\\circ\\text{C}$; nhỏ nhất ở cột thấp nhất là $%d^\\circ\\text{C}$.' % (mx_h, mn_l)),
        ('Chênh lệch giữa nhiệt độ cao nhất và thấp nhất trong ngày Thứ Hai là $%d^\\circ\\text{C}$' % (high_t[0] - low_t[0] + 2),
         'Sai. Ngày Thứ Hai chênh lệch là $%d - %d = %d^\\circ\\text{C}$.' % (high_t[0], low_t[0], high_t[0] - low_t[0])),
    )
    p4 = (
        ('\\True Dữ liệu bảng trên được thu thập bằng cách tham khảo bản tin dự báo thời tiết có sẵn',
         'Đúng. Lấy thông tin từ trang web hay bản tin khí tượng là thu thập từ nguồn có sẵn.'),
        ('Nhiệt độ cao nhất của tất cả các ngày đều nhỏ hơn $25^\\circ\\text{C}$',
         'Sai. Giá trị cao nhất đạt tới $%d^\\circ\\text{C} \\ge 25^\\circ\\text{C}$.' % mx_h),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
