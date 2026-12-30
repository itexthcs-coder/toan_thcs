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


def bt_dang4_p3_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'I'])
    m = random.choice([2, 3, 4])
    k = random.choice([1, 2, 3])
    rays = m + k + 2
    tot = rays * (rays - 1) // 2
    non_str = tot - 2  # 1 pair (xy) + 1 pair from the m and k rays
    kq_str = str(non_str)
    noidungcauhoi = ('Cho đường thẳng $xy$ và điểm $%s$ nằm trên đường thẳng $xy$. Từ $%s$, vẽ thêm $%d$ tia phân biệt nằm ở nửa mặt phẳng trên bờ $xy$ và $%d$ tia phân biệt nằm ở nửa mặt phẳng dưới bờ $xy$ (không trùng $%sx, %sy$). Biết trong số $%d$ tia vẽ thêm đó có đúng một cặp gồm $1$ tia ở phía trên và $1$ tia ở phía dưới đối nhau. Hỏi tại đỉnh $%s$ có tất cả bao nhiêu góc \\textbf{không phải} là góc bẹt?' % (v, v, m, k, v, v, m + k, v))
    loigiai = ('Tổng số tia phân biệt chung gốc $%s$ là: $2 + %d + %d = %d$ (tia).\\\\\nTổng số góc (kể cả góc bẹt) tạo bởi $%d$ tia chung gốc $%s$ là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nTrong các tia đó chỉ có đúng $2$ cặp tia đối nhau ($%sx, %sy$ và $1$ cặp tia đối nhau trong số các tia vẽ thêm), tạo thành $2$ góc bẹt.\\\\\nVậy số góc không phải góc bẹt là: $%d - 2 = %d$ (góc).' % (v, m, k, rays, rays, v, rays, rays - 1, tot, v, v, tot, non_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
