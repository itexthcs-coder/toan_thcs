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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang7_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    n = random.choice([5, 6, 7])
    m = random.choice([2, 3])
    c_n = n * (n - 1) // 2
    c_nm = (n + m) * (n + m - 1) // 2
    diff = c_nm - c_n
    noidungcauhoi = (
        'Cho $n$ tia phân biệt chung gốc $%s$ ($n \\ge 2$), trong đó không có hai tia nào đối nhau.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy giải thích vì sao tổng số góc đỉnh $%s$ tạo thành từ $n$ tia đó là $\\dfrac{n(n - 1)}{2}$ và tính số góc khi $n = %d$.\n'
        '\\item Từ $%d$ tia ban đầu ở câu a), nếu vẽ thêm $%d$ tia phân biệt chung gốc $%s$ nữa (sao cho không có hai tia nào đối nhau) thì số góc tăng thêm bao nhiêu góc?\n'
        '\\end{enumEX}'
    ) % (v, v, n, n, m, v)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi tia trong $n$ tia chung gốc $%s$ ghép với $n - 1$ tia còn lại tạo ra $n - 1$ góc, nên có $n(n - 1)$ lượt ghép cặp.\\\\\n'
        'Tuy nhiên, mỗi góc đều được tính hai lần (ví dụ $\\widehat{x%sy}$ và $\\widehat{y%sx}$ là một), nên số góc phân biệt là $\\dfrac{n(n - 1)}{2}$.\\\\\n'
        'Khi $n = %d$, số góc tạo thành là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\n'
        '\\item Khi vẽ thêm $%d$ tia, tổng số tia chung gốc $%s$ là $%d + %d = %d$ (tia).\\\\\n'
        'Số góc tạo thành lúc sau là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\n'
        'Vậy số góc tăng thêm là: $%d - %d = %d$ (góc).\n'
        '\\end{enumEX}'
    ) % (v, v, v, n, n, n - 1, c_n, m, v, n, m, n + m, n + m, n + m - 1, c_nm, c_nm, c_n, diff)
    return _p4_wrap(noidungcauhoi, loigiai)
