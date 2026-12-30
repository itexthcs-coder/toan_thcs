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
def bt_dang14_p3_b6_c9_ds6(self):
    while True:
        n = random.choice([20, 25, 40, 50, 80, 100])
        a = random.choice([3, 4, 5])
        b = random.choice([1, 2])
        k = random.randint(int(0.2 * n), int(0.8 * n))
        T = a * k - b * (n - k)
        dec = Decimal(k) / Decimal(n)
        kq_str = _fmt_dec(dec)
        sd = format(dec.normalize(), 'f')
        if T != 0 and ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
            break
    noidungcauhoi = (
        'Trong một thí nghiệm thực hiện $%d$ lần: mỗi lần sự kiện $E$ xảy ra được cộng $%d$ điểm, mỗi lần $E$ không xảy ra bị trừ $%d$ điểm. '
        'Kết thúc $%d$ lần thử, tổng số điểm thu được là $%d$ điểm. '
        'Tính xác suất thực nghiệm của sự kiện $E$ (viết dưới dạng số thập phân dùng dấu phẩy).'
    ) % (n, a, b, n, T)
    loigiai = (
        'Nếu cả $%d$ lần đều không xảy ra $E$ thì tổng điểm là $-%d \\cdot %d = %d$.\\\\\n'
        'Mỗi lần $E$ xảy ra thay cho một lần không xảy ra làm tổng điểm tăng thêm $%d + %d = %d$ (điểm).\\\\\n'
        'Số lần sự kiện $E$ xảy ra là: $(%d - (%d)) : %d = %d$ (lần).\\\\\n'
        'Xác suất thực nghiệm của sự kiện $E$ là: $\\dfrac{%d}{%d} = %s$.'
    ) % (n, n, b, -b * n, a, b, a + b, T, -b * n, a + b, k, k, n, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
