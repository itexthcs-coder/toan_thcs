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
def bt_dang20_p3_b2_c8_hh6(self):
    a = random.choice([5, 6, 7, 8, 9])
    b = random.choice([5, 6, 7, 8, 9])
    k = random.randint(1, a - 2)
    m = random.randint(1, b - 2)
    bw_oa = a - 1 - k
    bw_ob = b - 1 - m
    num_trees = bw_oa + bw_ob + 1
    per_tree = random.choice(['0,2', '0,5', '1,5'])
    if num_trees > 6 and per_tree == '1,5':
        per_tree = '0,5'
    per_dec = Decimal(per_tree.replace(',', '.'))
    water_dec = (Decimal(str(num_trees)) * per_dec).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    if water_dec == water_dec.to_integral_value():
        kq_str = str(int(water_dec))
    else:
        kq_str = str(water_dec).replace('.', ',')
    noidungcauhoi = (
        'Dọc theo một con đường thẳng $xy$ có một cây cổ thụ trồng tại vị trí $O$. Trên tia $Ox$ người ta trồng thêm $%d$ cây xanh (khác $O$), trên tia $Oy$ trồng thêm $%d$ cây xanh (khác $O$). '
        'Chọn một cây $A$ trên tia $Ox$ sao cho có đúng $%d$ cây trên tia $Ox$ nằm khác phía với $O$ đối với cây $A$, và chọn một cây $B$ trên tia $Oy$ sao cho có đúng $%d$ cây trên tia $Oy$ nằm khác phía với $O$ đối với cây $B$. '
        'Biết rằng bác lao công chỉ tưới nước cho tất cả các cây nằm giữa hai cây $A$ và $B$ (tính cả cây cổ thụ tại $O$), mỗi cây cần đúng $%s$ lít nước. '
        'Hỏi bác lao công cần dùng tất cả bao nhiêu lít nước?'
    ) % (a, b, k, m, per_tree)
    loigiai = (
        '- Trên tia $Ox$ có $%d$ cây (khác $O$). Các cây nằm khác phía với $O$ đối với $A$ là những cây ở phía ngoài $A$. Vì có $%d$ cây như vậy nên số cây nằm giữa $O$ và $A$ là: $%d - 1 - %d = %d$ (cây).\\\\\n'
        '- Tương tự, trên tia $Oy$ có $%d$ cây (khác $O$) và có $%d$ cây ở phía ngoài $B$, nên số cây nằm giữa $O$ và $B$ là: $%d - 1 - %d = %d$ (cây).\\\\\n'
        '- Kể cả $1$ cây cổ thụ tại $O$ cũng nằm giữa $A$ và $B$, tổng số cây cần tưới nước là: $%d + %d + 1 = %d$ (cây).\\\\\n'
        'Vậy tổng lượng nước bác lao công cần dùng là: $%d \\cdot %s = %s$ (lít).'
    ) % (a, k, a, k, bw_oa, b, m, b, m, bw_ob, bw_oa, bw_ob, num_trees, num_trees, per_tree, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
