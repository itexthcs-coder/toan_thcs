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


def bt_dang10_p3_b5_c8_hh6(self):
    v = random.choice(['O', 'A', 'M'])
    n = random.choice([4, 5, 6, 7, 8])
    ang_cnt = n * (n - 1) // 2
    seg_cnt = (n + 1) * n // 2
    ans = ang_cnt + seg_cnt
    kq_str = str(ans)
    noidungcauhoi = ('Cho $%d$ tia phân biệt chung gốc $%s$ không có hai tia nào đối nhau. Trên mỗi tia đó lấy một điểm khác $%s$ sao cho trong $%d$ điểm (gồm $%d$ điểm vừa lấy và điểm $%s$) không có ba điểm nào thẳng hàng. Tính tổng của số góc đỉnh $%s$ tạo bởi $%d$ tia đã cho và số đoạn thẳng nối hai trong $%d$ điểm nói trên.' % (n, v, v, n + 1, n, v, v, n, n + 1))
    loigiai = ('- Số góc có đỉnh $%s$ tạo bởi $%d$ tia chung gốc là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\n- Có $%d + 1 = %d$ điểm phân biệt (không có $3$ điểm nào thẳng hàng), nên số đoạn thẳng nối hai điểm là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).\\\\\nVậy tổng cần tìm là: $%d + %d = %d$.' % (v, n, n, n - 1, ang_cnt, n, n + 1, n + 1, n, seg_cnt, ang_cnt, seg_cnt, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
