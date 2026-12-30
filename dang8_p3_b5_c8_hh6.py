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


def bt_dang8_p3_b5_c8_hh6(self):
    v = random.choice(['O', 'I', 'M'])
    k = random.choice([1, 2, 3, 4])
    tot_rays = k + 4
    tot_ang = tot_rays * (tot_rays - 1) // 2
    non_str = tot_ang - 2
    kq_str = str(non_str)
    noidungcauhoi = ('Cho hai đường thẳng $xy$ và $zt$ cắt nhau tại điểm $%s$. Vẽ thêm $%d$ tia phân biệt chung gốc $%s$ không trùng với bốn tia $%sx, %sy, %sz, %st$ và trong $%d$ tia vẽ thêm không có hai tia nào đối nhau. Hỏi tại $%s$ có tất cả bao nhiêu góc \\textbf{không phải} là góc bẹt?' % (v, k, v, v, v, v, v, k, v))
    loigiai = ('Hai đường thẳng $xy, zt$ cắt nhau tại $%s$ tạo thành $4$ tia chung gốc $%s$ (gồm $2$ cặp tia đối nhau).\\\\\nKhi vẽ thêm $%d$ tia, tổng số tia chung gốc $%s$ là $4 + %d = %d$ (tia).\\\\\nTổng số góc (kể cả góc bẹt) là: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nVì mỗi tia vẽ thêm không đối với tia nào trong $4$ tia cũ (tia đối của một tia cũ chính là tia cũ còn lại) và không đối với nhau nên vẫn chỉ có đúng $2$ góc bẹt là $\\widehat{x%sy}$ và $\\widehat{z%st}$.\\\\\nVậy số góc không phải góc bẹt là: $%d - 2 = %d$ (góc).' % (v, v, k, v, k, tot_rays, tot_rays, tot_rays - 1, tot_ang, v, v, tot_ang, non_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
