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


def bt_dang20_p3_b5_c8_hh6(self):
    # Real-world 5: Den pha san khau O chieu k tia sang, bat them m tia nua
    k = random.choice([4, 5, 6])
    m = random.choice([2, 3, 4])
    old_c = k * (k - 1) // 2
    new_c = (k + m) * (k + m - 1) // 2
    diff = new_c - old_c
    kq_str = str(diff)
    noidungcauhoi = ('Một giàn đèn sân khấu đặt tại vị trí $O$ ban đầu phát ra $%d$ tia sáng phân biệt cùng hướng về một phía (không có hai tia nào đối nhau). Để tăng độ phủ sáng, kĩ thuật viên bật thêm $%d$ tia sáng mới chung gốc $O$ (vẫn bảo đảm tất cả các tia phân biệt và không có hai tia nào đối nhau). Hỏi số góc tạo bởi hai tia sáng bất kì có đỉnh $O$ tăng thêm bao nhiêu góc?' % (k, m))
    loigiai = ('Ban đầu $%d$ tia sáng chung gốc $O$ tạo thành: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nSau khi bật thêm $%d$ tia, tổng số tia sáng chung gốc $O$ là: $%d + %d = %d$ (tia), tạo thành: $\\dfrac{%d \\cdot %d}{2} = %d$ (góc).\\\\\nVậy số góc đỉnh $O$ tăng thêm là: $%d - %d = %d$ (góc).' % (k, k, k - 1, old_c, m, k, m, k + m, k + m, k + m - 1, new_c, new_c, old_c, diff))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
