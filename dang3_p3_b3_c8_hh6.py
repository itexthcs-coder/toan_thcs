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
def bt_dang3_p3_b3_c8_hh6(self):
    n = random.choice([4, 5, 6, 7, 8, 9, 10, 11, 12])
    k = random.choice([2, 3, 4])
    c1 = int(sp.binomial(n, 2))
    c2 = int(sp.binomial(n + k, 2))
    delta = c2 - c1
    k_pairs = int(sp.binomial(k, 2))
    kq_str = str(n)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ có $n$ điểm phân biệt ($n \\ge 2$). Nếu lấy thêm $%d$ điểm phân biệt mới nằm trên đường thẳng $xy$ (không trùng với $n$ điểm đã có) '
        'thì số đoạn thẳng tạo bởi hai trong tất cả các điểm trên hình tăng thêm đúng $%d$ đoạn thẳng so với lúc đầu. Tìm $n$.'
    ) % (k, delta)
    loigiai = (
        'Số đoạn thẳng tăng thêm gồm:\\\\\n'
        '- Các đoạn thẳng nối $1$ điểm mới với $1$ điểm ban đầu: $%d \\cdot n$ (đoạn thẳng).\\\\\n'
        '- Các đoạn thẳng nối từng cặp $2$ điểm trong $%d$ điểm mới với nhau: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).\\\\\n'
        'Theo đề bài, ta có: $%d \\cdot n + %d = %d \\Rightarrow %d \\cdot n = %d - %d = %d \\Rightarrow n = %d$.'
    ) % (k, k, k, k - 1, k_pairs, k, k_pairs, delta, k, delta, k_pairs, delta - k_pairs, n)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
