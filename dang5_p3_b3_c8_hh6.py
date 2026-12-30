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
def bt_dang5_p3_b3_c8_hh6(self):
    k = random.choice([4, 5, 6, 7, 8])
    m = random.choice([3, 4, 5, 6])
    on_d = k - 1
    cross = k * m
    out_only = int(sp.binomial(m, 2))
    ans = on_d + cross + out_only
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho đường thẳng $d$. Lấy $%d$ điểm phân biệt nằm trên đường thẳng $d$ và $%d$ điểm phân biệt nằm ngoài đường thẳng $d$ sao cho ngoài $%d$ điểm trên $d$ thì không có ba điểm nào khác thẳng hàng. '
        'Hỏi trong tất cả các đoạn thẳng có hai đầu mút là hai trong $%d$ điểm đã cho, có bao nhiêu đoạn thẳng mà giữa hai đầu mút của nó không chứa thêm điểm nào trong các điểm còn lại?'
    ) % (k, m, k, k + m)
    loigiai = (
        'Các đoạn thẳng có hai đầu mút là hai điểm đã cho và không chứa thêm điểm nào nằm giữa gồm ba loại:\\\\\n'
        '1. Hai đầu mút cùng nằm trên đường thẳng $d$: Để không có điểm nào nằm giữa, hai đầu mút phải là hai điểm kề nhau dọc theo $d$, nên có $%d - 1 = %d$ (đoạn thẳng).\\\\\n'
        '2. Một đầu mút trên $d$ và một đầu mút ngoài $d$: Vì ngoài $%d$ điểm trên $d$ không có ba điểm nào thẳng hàng, nên tất cả $%d \\cdot %d = %d$ (đoạn thẳng) loại này đều thỏa mãn.\\\\\n'
        '3. Hai đầu mút đều nằm ngoài $d$: Tương tự không có điểm thứ ba nào thẳng hàng cùng hai đầu mút này, nên có $\\dfrac{%d \\cdot %d}{2} = %d$ (đoạn thẳng).\\\\\n'
        'Vậy tổng số đoạn thẳng thỏa mãn là: $%d + %d + %d = %d$ (đoạn thẳng).'
    ) % (k, on_d, k, k, m, cross, m, m - 1, out_only, on_d, cross, out_only, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
