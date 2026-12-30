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


def bt_dang17_p2_b1_c9_ds6(self):
    bad_class = random.choice([87, 95, -5])
    goods = random.sample([35, 38, 40, 41, 42, 36], 4)
    all_ss = goods + [bad_class]
    random.shuffle(all_ss)
    glasses = [random.randint(8, 16) for _ in range(4)]
    tot_gl = sum(glasses)
    noidungcauhoi = (
        'Để chuẩn bị dự án học tập, bạn Quân thu thập số liệu về sĩ số của $5$ lớp khối $6$ là %s và thống kê số học sinh đeo kính ở $4$ lớp $6A, 6B, 6C, 6D$ lần lượt là $%d, %d, %d, %d$.'
    ) % ('; '.join('$%d$' % x for x in all_ss), glasses[0], glasses[1], glasses[2], glasses[3])
    p1 = (
        ('\\True Cả hai dãy thông tin bạn Quân thu thập được đều là số liệu',
         'Đúng. Cả sĩ số lớp học và số học sinh đeo kính đều được biểu thị bằng số.'),
        ('Dãy số liệu sĩ số lớp học không có giá trị nào bất hợp lí',
         'Sai. Giá trị $%d$ không hợp lí với sĩ số thực tế của một lớp học.' % bad_class),
    )
    p2 = (
        ('\\True Trong dãy sĩ số $5$ lớp khối $6$, số liệu $%d$ là không hợp lí' % bad_class,
         'Đúng. Một lớp học khối $6$ bình thường khoảng $30$ đến $45$ học sinh, nên $%d$ là không hợp lí.' % bad_class),
        ('Tổng số học sinh đeo kính của bốn lớp $6A, 6B, 6C, 6D$ là $%d$ học sinh' % (tot_gl + 3),
         'Sai. Tổng số học sinh đeo kính là $%d + %d + %d + %d = %d$.' % (glasses[0], glasses[1], glasses[2], glasses[3], tot_gl)),
    )
    p3 = (
        ('\\True Tổng số học sinh đeo kính ở cả bốn lớp $6A, 6B, 6C, 6D$ là $%d$ học sinh' % tot_gl,
         'Đúng. $%d + %d + %d + %d = %d$ (học sinh).' % (glasses[0], glasses[1], glasses[2], glasses[3], tot_gl)),
        ('Số học sinh đeo kính ở mỗi lớp lớn hơn sĩ số lớp đó',
         'Sai. Số học sinh đeo kính ($%d$ đến $%d$) luôn nhỏ hơn sĩ số lớp ($35$ đến $42$).' % (min(glasses), max(glasses))),
    )
    p4 = (
        ('\\True Phương pháp phù hợp để đếm số bạn đeo kính trong lớp học của mình là quan sát và đếm trực tiếp',
         'Đúng. Quan sát trực tiếp và đếm số học sinh đeo kính trong lớp là nhanh và chính xác nhất.'),
        ('Không thể dùng phương pháp quan sát để biết số bạn đeo kính trong lớp',
         'Sai. Đeo kính là đặc điểm dễ thấy bằng mắt nên rất phù hợp để quan sát trực tiếp.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
