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


def bt_dang14_p3_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    n = random.choice([3, 4, 5])
    x_val = random.choice([2, 3, 4, 5])
    n1 = n + x_val
    old_c = n * (n - 1) // 2
    new_c = n1 * (n1 - 1) // 2
    diff = new_c - old_c
    kq_str = str(x_val)
    noidungcauhoi = ('Cho $%d$ tia phân biệt chung gốc $%s$ không có hai tia nào đối nhau. Khi vẽ thêm $x$ tia phân biệt chung gốc $%s$ nữa (vẫn bảo đảm không có hai tia nào đối nhau), người ta đếm được số góc đỉnh $%s$ tăng thêm đúng $%d$ góc. Giá trị của $x$ bằng bao nhiêu?' % (n, v, v, v, diff))
    loigiai = ('Ban đầu $%d$ tia chung gốc $%s$ tạo thành: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nSau khi vẽ thêm $x$ tia, tổng số góc tạo thành là: $%d + %d = %d$ (góc).\\\\\nGọi tổng số tia lúc sau là $m = %d + x$. Ta có $\\dfrac{m(m - 1)}{2} = %d \\Rightarrow m(m - 1) = %d = %d \\cdot %d$.\\\\\nSuy ra $m = %d$, vậy số tia vẽ thêm là: $x = %d - %d = %d$.' % (n, v, n, n - 1, old_c, old_c, diff, new_c, n, new_c, 2 * new_c, n1, n1 - 1, n1, n1, n, x_val))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
