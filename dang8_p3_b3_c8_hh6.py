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
def bt_dang8_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'M', 'N', 'B', 'P', 'Q'], 4)
    pA, pM, pN, pB = pts
    v1 = random.choice([2, 3, 4])
    an = random.choice([11, 12, 13, 14])
    v2 = v1 + an
    v3 = random.choice([2, 3, 5])
    mb = random.choice([10, 12, 13])
    v4 = v3 + mb
    mn = random.choice([3, 4, 5, 6])
    ab = an + mb - mn
    kq_str = str(mn)
    noidungcauhoi = (
        'Cho bốn điểm $%s, %s, %s, %s$ thẳng hàng theo thứ tự đó sao cho $%s%s = %d\\text{ cm}$. '
        'Đặt thước thẳng lần thứ nhất thì điểm $%s$ trùng vạch $%d\\text{ cm}$ và điểm $%s$ trùng vạch $%d\\text{ cm}$. '
        'Đặt thước thẳng lần thứ hai thì điểm $%s$ trùng vạch $%d\\text{ cm}$ và điểm $%s$ trùng vạch $%d\\text{ cm}$. '
        'Tính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).'
    ) % (pA, pM, pN, pB, pA, pB, ab, pA, v1, pN, v2, pM, v3, pB, v4, pM, pN)
    loigiai = (
        'Từ hai lần đo bằng thước thẳng ta có:\\\\\n'
        '- $%s%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        '- $%s%s = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        'Vì bốn điểm $%s, %s, %s, %s$ xếp theo thứ tự đó nên $%s%s + %s%s = %s%s + %s%s$.\\\\\n'
        'Suy ra độ dài đoạn thẳng $%s%s$ là: $%s%s + %s%s - %s%s = %d + %d - %d = %d\\text{ (cm)}$.'
    ) % (pA, pN, v2, v1, an, pM, pB, v4, v3, mb, pA, pM, pN, pB, pA, pN, pM, pB, pA, pB, pM, pN, pM, pN, pA, pN, pM, pB, pA, pB, an, mb, ab, mn)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
