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
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang15_p4_b1_c8_hh6(self):
    p = random.choice([4, 5, 6])
    x_ans = random.choice([3, 4, 5, 6, 7])
    c_p = int(sp.binomial(p, 2))
    L = c_p + 1 + p * x_ans
    d = random.choice(['d', 'a', 'm'])
    noidungcauhoi = (
        'Cho $%d$ điểm phân biệt nằm ngoài đường thẳng $%s$ và không có ba điểm nào thẳng hàng. Trên đường thẳng $%s$ lấy thêm $x$ điểm phân biệt ($x \\ge 2$) sao cho ngoài các điểm trên $%s$ thì không có ba điểm nào khác thẳng hàng. Biết rằng qua từng cặp điểm trong tổng số $%d + x$ điểm đó vẽ được tất cả $%d$ đường thẳng phân biệt.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đường thẳng nối các cặp điểm trong $%d$ điểm ban đầu và viết biểu thức tính tổng số đường thẳng phân biệt vẽ được theo $x$.\n'
        '\\item Tìm số điểm $x$ được lấy trên đường thẳng $%s$.\n'
        '\\end{enumEX}'
    ) % (p, d, d, d, p, L, p, d)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số đường thẳng nối từng cặp trong $%d$ điểm ban đầu (không có ba điểm nào thẳng hàng) là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\\\\\n'
        'Ngoài ra còn có $1$ đường thẳng $%s$ (đi qua cả $x$ điểm trên $%s$) và $%d \\cdot x$ đường thẳng nối $1$ điểm trong $%d$ điểm ban đầu với $1$ điểm trong $x$ điểm trên $%s$.\\\\\n'
        'Vậy biểu thức tổng số đường thẳng vẽ được theo $x$ là: $%d + 1 + %dx = %d + %dx$.\n'
        '\\item Theo đề bài ta có: $%d + %dx = %d \\Rightarrow %dx = %d - %d = %d \\Rightarrow x = %d : %d = %d$.\\\\\n'
        'Vậy trên đường thẳng $%s$ đã lấy $x = %d$ điểm.\n'
        '\\end{enumEX}'
    ) % (p, p, p - 1, c_p, d, d, p, p, d, c_p, p, c_p + 1, p, c_p + 1, p, L, p, L, c_p + 1, p * x_ans, p * x_ans, p, x_ans, d, x_ans)
    return _p4_wrap(noidungcauhoi, loigiai)
