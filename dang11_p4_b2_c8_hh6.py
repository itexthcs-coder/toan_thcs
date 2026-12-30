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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang11_p4_b2_c8_hh6(self):
    a = random.choice([3, 4, 5, 6])
    b = random.choice([3, 4, 5, 6])
    old_pairs = int(sp.binomial(a, 2))
    new_pairs = int(sp.binomial(a + b, 2))
    delta = new_pairs - old_pairs
    two_delta = 2 * delta
    factor2 = 2 * a + b - 1
    noidungcauhoi = (
        'Cho $%d$ tia phân biệt chung gốc $O$. Người ta vẽ thêm một số tia phân biệt mới chung gốc $O$ sao cho không có tia mới nào trùng với $%d$ tia ban đầu.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số cặp hai tia phân biệt chung gốc $O$ lúc đầu. Nếu vẽ thêm $2$ tia mới thỏa mãn điều kiện trên thì số cặp tia chung gốc $O$ tăng thêm bao nhiêu cặp?\n'
        '\\item Để số cặp hai tia phân biệt chung gốc $O$ tăng thêm đúng $%d$ cặp so với lúc đầu, người ta cần vẽ thêm bao nhiêu tia mới chung gốc $O$?\n'
        '\\end{enumEX}'
    ) % (a, a, delta)
    sub_b = 2
    sub_new = int(sp.binomial(a + sub_b, 2))
    sub_diff = sub_new - old_pairs
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số cặp hai tia phân biệt chung gốc $O$ lúc đầu là: $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        'Nếu vẽ thêm $2$ tia mới thì tổng số tia là $%d + 2 = %d$ (tia), tạo thành $\\dfrac{%d \\cdot %d}{2} = %d$ (cặp).\\\\\n'
        'Khi đó số cặp tia tăng thêm là: $%d - %d = %d$ (cặp).\n'
        '\\item Gọi $k$ ($k \\in \\mathbb{N}^*$) là số tia mới cần vẽ thêm, khi đó tổng số tia là $%d + k$.\\\\\n'
        'Số cặp tia tăng thêm bằng số cặp gồm $1$ tia mới với $1$ tia cũ ($%d \\cdot k$ cặp) cộng với số cặp giữa $k$ tia mới với nhau $\\left(\\dfrac{k(k - 1)}{2}\\text{ cặp}\\right)$.\\\\\n'
        'Theo đề bài ta có:\\\\\n'
        '$%d \\cdot k + \\dfrac{k(k - 1)}{2} = %d \\Rightarrow k(%d + k - 1) = %d$.\\\\\n'
        'Vì $k < %d + k - 1$ và $k$ là ước tự nhiên của $%d$, thử các giá trị tự nhiên nhỏ ta thấy với $k = %d$ thì $%d \\cdot %d = %d$ (thỏa mãn).\\\\\n'
        'Vậy cần vẽ thêm $%d$ tia mới chung gốc $O$.\n'
        '\\end{enumEX}'
    ) % (a, a - 1, old_pairs, a, a + sub_b, a + sub_b, a + sub_b - 1, sub_new, sub_new, old_pairs, sub_diff, a, a, a, delta, 2 * a, two_delta, 2 * a, two_delta, b, b, factor2, two_delta, b)
    return _p4_wrap(noidungcauhoi, loigiai)
