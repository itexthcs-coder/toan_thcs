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


def bt_dang16_p3_b2_c9_ds6(self):
    ns = random.choice([5, 10])
    nm = random.choice([15, 20])
    nl = random.choice([5, 10, 15])
    raw = ['S'] * ns + ['M'] * nm + ['L'] * nl
    random.shuffle(raw)
    tot = ns + nm + nl
    price_k = random.choice([120, 150, 200])
    rev_k = tot * price_k
    while rev_k >= 9900:
        nm = 15
        nl = 10
        raw = ['S'] * ns + ['M'] * nm + ['L'] * nl
        random.shuffle(raw)
        tot = ns + nm + nl
        rev_k = tot * price_k
    rev_m = Decimal(rev_k) / Decimal(1000)
    kq_str = _fmt_dec(rev_m)
    raw_txt = ', '.join(raw)
    noidungcauhoi = 'Một cửa hàng bán đồng giá $%d$ nghìn đồng mỗi chiếc áo không phân biệt cỡ. Dữ liệu ghi lại cỡ áo bán ra trong tuần như sau:\\\\\n%s.\\\\\nNếu lập bảng thống kê theo ba cỡ $S, M, L$ và tính tổng doanh thu trong tuần của cửa hàng (đơn vị: triệu đồng, viết dưới dạng số thập phân dùng dấu phẩy nếu cần), kết quả bằng bao nhiêu triệu đồng?' % (price_k, raw_txt)
    loigiai = 'Đếm từ dãy dữ liệu: cỡ $S$ bán $%d$ chiếc, cỡ $M$ bán $%d$ chiếc, cỡ $L$ bán $%d$ chiếc.\\\\\nTổng số áo bán ra là: $%d + %d + %d = %d$ (chiếc).\\\\\nTổng doanh thu là: $%d \\cdot %d = %d$ (nghìn đồng) $= %s$ (triệu đồng). Vậy đáp án là $%s$.' % (ns, nm, nl, ns, nm, nl, tot, tot, price_k, rev_k, kq_str, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
