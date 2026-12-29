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

def bt_dang8_p4_b1_c8_hh6(self):
    n = random.choice([7, 8, 9, 10, 11])
    k = random.choice([3, 4, 5])
    while k >= n:
        k = random.choice([3, 4])
    S1 = int(sp.binomial(n, 2))
    c_k = int(sp.binomial(k, 2))
    S2 = S1 - (c_k - 1)
    diff = S1 - S2
    noidungcauhoi = (
        'Cho $n$ điểm phân biệt ($n \\ge 6$), trong đó có đúng $k$ điểm thẳng hàng ($k \\ge 3$), ngoài ra không có ba điểm nào khác thẳng hàng. Biết rằng nếu trong $n$ điểm đó không có ba điểm nào thẳng hàng thì vẽ được $%d$ đường thẳng, còn trong thực tế chỉ vẽ được $%d$ đường thẳng đi qua ít nhất hai điểm.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm tổng số điểm ban đầu $n$.\n'
        '\\item Tìm số điểm thẳng hàng $k$.\n'
        '\\end{enumEX}'
    ) % (S1, S2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Khi không có ba điểm nào thẳng hàng, số đường thẳng vẽ được qua $n$ điểm là $\\dfrac{n(n - 1)}{2}$.\\\\\n'
        'Theo đề bài: $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d = %d \\cdot %d$.\\\\\n'
        'Vì $n$ là số tự nhiên ($n \\ge 6$) nên $n = %d$.\n'
        '\\item Số đường thẳng bị giảm đi do có $k$ điểm thẳng hàng là: $%d - %d = %d$ (đường thẳng).\\\\\n'
        'Vì $k$ điểm thẳng hàng chỉ tạo ra $1$ đường thẳng thay vì $\\dfrac{k(k - 1)}{2}$ đường thẳng nên:\\\\\n'
        '$\\dfrac{k(k - 1)}{2} - 1 = %d \\Rightarrow \\dfrac{k(k - 1)}{2} = %d \\Rightarrow k(k - 1) = %d = %d \\cdot %d$.\\\\\n'
        'Vì $k$ là số tự nhiên ($k \\ge 3$) nên $k = %d$.\n'
        '\\end{enumEX}'
    ) % (S1, 2 * S1, n, n - 1, n, S1, S2, diff, diff, c_k, 2 * c_k, k, k - 1, k)
    return _p4_wrap(noidungcauhoi, loigiai)
