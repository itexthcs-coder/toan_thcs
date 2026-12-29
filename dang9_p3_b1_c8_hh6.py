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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang9_p3_b1_c8_hh6(self):
    n = random.choice([5, 6, 7, 8, 9, 10, 11, 12])
    k = random.choice([2, 3])
    delta = int(sp.binomial(n + k, 2) - sp.binomial(n, 2))
    kq_str = str(n)
    if k == 2:
        noidungcauhoi = ('Cho $n$ điểm phân biệt, trong đó không có ba điểm nào thẳng hàng. Nếu lấy thêm $2$ điểm phân biệt mới sao cho trong tất cả $n + 2$ điểm vẫn không có ba điểm nào thẳng hàng thì số đường thẳng đi qua các cặp điểm tăng thêm $%d$ đường thẳng. Tìm $n$.' % delta)
        loigiai = (
            'Lấy thêm điểm thứ nhất (điểm thứ $n + 1$), nối với $n$ điểm ban đầu ta vẽ thêm được $n$ đường thẳng mới.\\\\\n'
            'Lấy thêm điểm thứ hai (điểm thứ $n + 2$), nối với $n + 1$ điểm đã có ta vẽ thêm được $n + 1$ đường thẳng mới.\\\\\n'
            'Theo đề bài, tổng số đường thẳng tăng thêm là $%d$, nên:\\\\\n'
            '$n + (n + 1) = %d \\Rightarrow 2n + 1 = %d \\Rightarrow 2n = %d \\Rightarrow n = %d$.'
        ) % (delta, delta, delta, delta - 1, n)
    else:
        noidungcauhoi = ('Cho $n$ điểm phân biệt, trong đó không có ba điểm nào thẳng hàng. Nếu lấy thêm $3$ điểm phân biệt mới sao cho trong tất cả $n + 3$ điểm vẫn không có ba điểm nào thẳng hàng thì số đường thẳng đi qua các cặp điểm tăng thêm $%d$ đường thẳng. Tìm $n$.' % delta)
        loigiai = (
            'Khi thêm lần lượt $3$ điểm mới mà không có ba điểm nào thẳng hàng:\\\\\n'
            '- Điểm thứ nhất thêm $n$ đường thẳng.\\\\\n'
            '- Điểm thứ hai thêm $n + 1$ đường thẳng.\\\\\n'
            '- Điểm thứ ba thêm $n + 2$ đường thẳng.\\\\\n'
            'Theo đề bài: $n + (n + 1) + (n + 2) = %d \\Rightarrow 3n + 3 = %d \\Rightarrow 3n = %d \\Rightarrow n = %d$.'
        ) % (delta, delta, delta - 3, n)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
