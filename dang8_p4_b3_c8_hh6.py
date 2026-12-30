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
def bt_dang8_p4_b3_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10])
    s1 = int(sp.binomial(n, 2))
    s2 = s1 + random.choice([2, 3])
    n_prev = n
    n_next = n + 1
    s_next = int(sp.binomial(n_next, 2))
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy $n$ điểm phân biệt ($n \\ge 2$).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giải thích vì sao tổng số đoạn thẳng có hai đầu mút là hai trong $n$ điểm đã cho luôn bằng $\\dfrac{n(n - 1)}{2}$. Từ đó tìm $n$ biết số đoạn thẳng tạo thành bằng $%d$.\n'
        '\\item Có tồn tại số tự nhiên $n$ nào sao cho $n$ điểm phân biệt trên đường thẳng tạo thành đúng $%d$ đoạn thẳng hay không? Giải thích.\n'
        '\\end{enumEX}'
    ) % (s1, s2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mỗi điểm trong $n$ điểm nối với $n - 1$ điểm còn lại được $n - 1$ đoạn thẳng, nhưng làm như vậy thì mỗi đoạn thẳng $AB$ (cũng là $BA$) được tính hai lần.\\\\\n'
        'Do đó tổng số đoạn thẳng tạo thành là $\\dfrac{n(n - 1)}{2}$.\\\\\n'
        'Khi số đoạn thẳng bằng $%d$, ta có: $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d$.\\\\\n'
        'Vì $n - 1$ và $n$ là hai số tự nhiên liên tiếp và $%d = %d \\cdot %d$ nên $n = %d$.\n'
        '\\item Giả sử có số tự nhiên $n$ ($n \\ge 2$) để tạo thành đúng $%d$ đoạn thẳng, khi đó: $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d$.\\\\\n'
        'Ta thấy với hai số tự nhiên liên tiếp thì: $(%d - 1) \\cdot %d = %d < %d < %d = %d \\cdot (%d - 1)$.\\\\\n'
        'Không có hai số tự nhiên liên tiếp nào có tích bằng $%d$. Vậy không tồn tại số điểm $n$ nào tạo thành đúng $%d$ đoạn thẳng.\n'
        '\\end{enumEX}'
    ) % (s1, s1, 2 * s1, 2 * s1, n - 1, n, n, s2, s2, 2 * s2, n_prev, n_prev, 2 * s1, 2 * s2, 2 * s_next, n_next, n_next, 2 * s2, s2)
    return _p4_wrap(noidungcauhoi, loigiai)
