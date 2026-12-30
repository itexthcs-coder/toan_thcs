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
def bt_dang13_p3_b6_c9_ds6(self):
    pool = [12, 15, 18, 21, 23, 24, 27, 30, 32, 35, 36, 42, 45, 48, 51, 54, 63]
    while True:
        nums = [random.choice(pool) for _ in range(20)]
        d = random.choice([3, 6])
        if d == 3:
            cond_txt = 'Số tạo thành chia hết cho $3$ nhưng \\textbf{không} chia hết cho $9$'
            k = sum(1 for v in nums if v % 3 == 0 and v % 9 != 0)
        else:
            cond_txt = 'Số tạo thành vừa chia hết cho $2$ vừa chia hết cho $3$'
            k = sum(1 for v in nums if v % 6 == 0)
        dec = Decimal(k) / Decimal(20)
        kq_str = _fmt_dec(dec)
        if 4 <= k <= 16 and len(kq_str) <= 4:
            break
    noidungcauhoi = (
        'Thực hiện $20$ lần thí nghiệm rút ngẫu nhiên hai thẻ để ghép thành số tự nhiên có hai chữ số, thu được dãy $20$ số sau:\\\\\n'
        '$%s$.\\\\\n'
        'Tính xác suất thực nghiệm (viết dạng số thập phân) của sự kiện “%s”.'
    ) % ('; '.join(str(x) for x in nums), cond_txt)
    loigiai = (
        'Trong $20$ số thu được, đếm thấy có $%d$ số thỏa mãn sự kiện “%s”.\\\\\n'
        'Xác suất thực nghiệm cần tìm là: $\\dfrac{%d}{20} = %s$.'
    ) % (k, cond_txt, k, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
