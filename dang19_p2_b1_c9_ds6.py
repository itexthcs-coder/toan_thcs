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


def bt_dang19_p2_b1_c9_ds6(self):
    tot = random.choice([60, 70, 80])
    hn = random.choice([18, 20, 22])
    bt_val = random.choice([8, 9, 10])
    hcm_val = random.choice([9, 11, 12])
    foreign = random.choice([20, 24, 26])
    while hn + bt_val + hcm_val >= tot:
        hn -= 2
    other = tot - (hn + bt_val + hcm_val)
    noidungcauhoi = (
        'Đọc đoạn bản tin thống kê giả định sau: "Trong $12$ ngày, cả nước ghi nhận thêm $%d$ ca mắc bệnh mới, trong đó có $%d$ người nước ngoài. Hiện Hà Nội có $%d$ trường hợp, kế đó là Thành phố Hồ Chí Minh $%d$ ca và Bình Thuận $%d$ ca; số ca còn lại ở các tỉnh khác."'
    ) % (tot, foreign, hn, hcm_val, bt_val)
    p1 = (
        ('\\True Số ca mắc mới ở ba địa phương Hà Nội, Thành phố Hồ Chí Minh và Bình Thuận cộng lại là $%d$ ca' % (hn + hcm_val + bt_val),
         'Đúng. $%d + %d + %d = %d$ (ca).' % (hn, hcm_val, bt_val, hn + hcm_val + bt_val)),
        ('Số ca mắc mới ở cả ba địa phương cộng lại là $%d$ ca' % (hn + hcm_val + bt_val + 4),
         'Sai. Tổng cộng là $%d + %d + %d = %d$ (ca).' % (hn, hcm_val, bt_val, hn + hcm_val + bt_val)),
    )
    p2 = (
        ('\\True Số ca mắc mới ở các tỉnh khác (ngoài ba địa phương trên) là $%d$ ca' % other,
         'Đúng. Số ca ở các tỉnh khác là $%d - %d = %d$ (ca).' % (tot, hn + hcm_val + bt_val, other)),
        ('Số ca mắc mới ở các tỉnh khác là $%d$ ca' % (other + 5),
         'Sai. Lấy $%d - (%d + %d + %d) = %d$ (ca).' % (tot, hn, hcm_val, bt_val, other)),
    )
    p3 = (
        ('\\True Việc lấy số liệu từ bản tin báo điện tử là thu thập dữ liệu từ nguồn có sẵn',
         'Đúng. Đọc báo điện tử lấy thông tin thống kê là thu thập từ nguồn có sẵn.'),
        ('Tên các địa phương "Hà Nội, Bình Thuận, Thành phố Hồ Chí Minh" là số liệu',
         'Sai. Tên các địa phương là dữ liệu không phải là số.'),
    )
    p4 = (
        ('\\True Trong ba địa phương nêu tên, Hà Nội có số ca mắc mới nhiều nhất và nhiều hơn Bình Thuận $%d$ ca' % (hn - bt_val),
         'Đúng. Hà Nội có $%d$ ca > $%d$ ca (TP.HCM) > $%d$ ca (Bình Thuận); hơn Bình Thuận $%d - %d = %d$ ca.' % (hn, hcm_val, bt_val, hn, bt_val, hn - bt_val)),
        ('Số người nước ngoài ($%d$ người) lớn hơn tổng số ca mắc của cả ba địa phương cộng lại' % foreign,
         'Sai. Tổng của ba địa phương là $%d > %d$.' % (hn + hcm_val + bt_val, foreign)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
