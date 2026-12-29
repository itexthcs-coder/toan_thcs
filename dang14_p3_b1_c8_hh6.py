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

def bt_dang14_p3_b1_c8_hh6(self):
    n = random.choice([7, 8, 9, 10, 11, 12])
    k = random.choice([3, 4, 5, 6])
    c_n = int(sp.binomial(n, 2))
    c_k = int(sp.binomial(k, 2))
    L = c_n - c_k + 1
    diff = c_n - L
    kq_str = str(k)
    noidungcauhoi = ('Cho $%d$ điểm phân biệt, trong đó có đúng $k$ điểm thẳng hàng ($k \\ge 3$), ngoài ra không có ba điểm nào khác thẳng hàng. Biết rằng qua các cặp điểm trong $%d$ điểm đã cho vẽ được tất cả $%d$ đường thẳng phân biệt. Tìm $k$.' % (n, n, L))
    loigiai = (
        'Nếu không có ba điểm nào thẳng hàng thì qua $%d$ điểm vẽ được: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\\\\\n'
        'Vì có $k$ điểm thẳng hàng nên số đường thẳng bị giảm đi là: $%d - %d = %d$ (đường thẳng).\\\\\n'
        'Mà $k$ điểm thẳng hàng chỉ tạo $1$ đường thẳng thay vì $\\dfrac{k(k - 1)}{2}$ đường thẳng, nên:\\\\\n'
        '$\\dfrac{k(k - 1)}{2} - 1 = %d \\Rightarrow \\dfrac{k(k - 1)}{2} = %d \\Rightarrow k(k - 1) = %d = %d \\cdot %d$.\\\\\n'
        'Vì $k$ là số tự nhiên ($k \\ge 3$) nên $k = %d$.'
    ) % (n, n, n - 1, c_n, c_n, L, diff, diff, c_k, 2 * c_k, k, k - 1, k)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
