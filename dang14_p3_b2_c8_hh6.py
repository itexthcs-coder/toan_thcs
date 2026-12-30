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
def bt_dang14_p3_b2_c8_hh6(self):
    a = random.choice([3, 4, 5, 6, 7, 8])
    b = random.choice([2, 3, 4, 5, 6])
    old_pairs = int(sp.binomial(a, 2))
    new_pairs = int(sp.binomial(a + b, 2))
    ans = new_pairs - old_pairs
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho $%d$ tia phân biệt chung gốc $O$. Nếu ta vẽ thêm $%d$ tia phân biệt khác chung gốc $O$ sao cho không có tia mới nào trùng với $%d$ tia đã cho, '
        'thì số cặp hai tia phân biệt chung gốc $O$ tăng thêm bao nhiêu cặp?'
    ) % (a, b, a)
    loigiai = (
        '- Số cặp hai tia phân biệt chung gốc $O$ ban đầu (từ $%d$ tia) là: $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        '- Sau khi vẽ thêm $%d$ tia mới, tổng số tia phân biệt chung gốc $O$ là $%d + %d = %d$ (tia), tạo thành: $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        'Vậy số cặp hai tia phân biệt chung gốc $O$ tăng thêm là: $%d - %d = %d$ (cặp).'
    ) % (a, a, a - 1, old_pairs, b, a, b, a + b, a + b, a + b - 1, new_pairs, new_pairs, old_pairs, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
