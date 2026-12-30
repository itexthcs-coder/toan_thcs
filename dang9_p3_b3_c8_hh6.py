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
def bt_dang9_p3_b3_c8_hh6(self):
    n = random.choice([8, 9, 10, 11, 12, 13, 14, 15])
    r = random.randint(2, n - 1)
    as_endpoint = n - 1
    between_cnt = (r - 1) * (n - r)
    ans = as_endpoint + between_cnt
    kq_str = str(ans)
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy $%d$ điểm phân biệt $A_1, A_2, \\dots, A_{%d}$ theo thứ tự từ trái sang phải. '
        'Hỏi trong tất cả các đoạn thẳng có hai đầu mút là hai trong $%d$ điểm đã cho, có tất cả bao nhiêu đoạn thẳng chứa điểm $A_{%d}$ (kể cả khi $A_{%d}$ là đầu mút hoặc nằm giữa hai đầu mút)?'
    ) % (n, n, n, r, r)
    loigiai = (
        'Các đoạn thẳng chứa điểm $A_{%d}$ gồm hai nhóm không trùng nhau:\\\\\n'
        '1. Điểm $A_{%d}$ là một đầu mút của đoạn thẳng: Nối $A_{%d}$ với $%d - 1 = %d$ điểm còn lại, được $%d$ đoạn thẳng.\\\\\n'
        '2. Điểm $A_{%d}$ nằm giữa hai đầu mút của đoạn thẳng: Một đầu mút nằm bên trái $A_{%d}$ (có $%d - 1 = %d$ cách chọn) và một đầu mút nằm bên phải $A_{%d}$ (có $%d - %d = %d$ cách chọn), được $%d \\cdot %d = %d$ (đoạn thẳng).\\\\\n'
        'Vậy tổng số đoạn thẳng chứa điểm $A_{%d}$ là: $%d + %d = %d$ (đoạn thẳng).'
    ) % (r, r, r, n, as_endpoint, as_endpoint, r, r, r, r - 1, r, n, r, n - r, r - 1, n - r, between_cnt, r, as_endpoint, between_cnt, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
