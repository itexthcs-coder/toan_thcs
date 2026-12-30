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
def bt_dang11_p3_b3_c8_hh6(self):
    a = random.choice([3, 4, 5, 6, 7])
    b = random.choice([3, 4, 5, 6, 7])
    n = a + b + 1
    num_seg = int(sp.binomial(n, 2))
    num_lines = 2 + a * b
    ans = num_seg - num_lines
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho hai đường thẳng $xy$ và $zt$ cắt nhau tại điểm $O$. Trên đường thẳng $xy$ lấy $%d$ điểm phân biệt khác $O$ và trên đường thẳng $zt$ lấy $%d$ điểm phân biệt khác $O$. '
        'Hỏi trong các điểm đã lấy trên hình (tính cả điểm $O$), số đoạn thẳng có hai đầu mút là hai trong các điểm đó nhiều hơn số đường thẳng phân biệt đi qua ít nhất hai điểm đó là bao nhiêu?'
    ) % (a, b)
    loigiai = (
        'Tổng số điểm trên hình (tính cả $O$) là: $%d + %d + 1 = %d$ (điểm).\\\\\n'
        '- Tổng số đoạn thẳng tạo bởi hai điểm bất kì trong $%d$ điểm là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).\\\\\n'
        '- Tổng số đường thẳng phân biệt đi qua ít nhất hai điểm gồm: $2$ đường thẳng $xy, zt$ và $%d \\cdot %d = %d$ đường thẳng nối một điểm trên $xy$ (khác $O$) với một điểm trên $zt$ (khác $O$), tất cả có $2 + %d = %d$ (đường thẳng).\\\\\n'
        'Vậy hiệu giữa số đoạn thẳng và số đường thẳng là: $%d - %d = %d$.'
    ) % (a, b, n, n, n, n - 1, num_seg, a, b, a * b, a * b, num_lines, num_seg, num_lines, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
