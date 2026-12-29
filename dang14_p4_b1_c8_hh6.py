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

def bt_dang14_p4_b1_c8_hh6(self):
    n = random.choice([4, 5, 6])
    m = random.choice([3, 4, 5])
    d = random.choice(['d', 'a', 'm'])
    cross = n * m
    c_m = int(sp.binomial(m, 2))
    total = 1 + cross + c_m
    c_nm = int(sp.binomial(n + m, 2))
    loss_n = int(sp.binomial(n, 2)) - 1
    noidungcauhoi = (
        'Trên đường thẳng $%s$ lấy $%d$ điểm phân biệt, ngoài đường thẳng $%s$ lấy $%d$ điểm phân biệt sao cho ngoài $%d$ điểm trên $%s$ thì không có ba điểm nào thẳng hàng (trong tổng số $%d$ điểm đã cho).\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số đường thẳng phân biệt đi qua $1$ điểm trên $%s$ và $1$ điểm ngoài $%s$; tính số đường thẳng đi qua các cặp điểm nằm ngoài $%s$.\n'
        '\\item Tính tổng số đường thẳng phân biệt vẽ được qua ít nhất hai điểm trong $%d$ điểm đã cho và kiểm tra lại kết quả bằng cách lấy tổng $\\dfrac{%d \\cdot %d}{2}$ trừ đi số đường thẳng bị trùng trên $%s$.\n'
        '\\end{enumEX}'
    ) % (d, n, d, m, n, d, n + m, d, d, d, n + m, n + m, n + m - 1, d)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item - Nối mỗi điểm trong $%d$ điểm trên $%s$ với $%d$ điểm ngoài $%s$ ta được: $%d \\cdot %d = %d$ (đường thẳng phân biệt).\\\\\n'
        '- Nối từng cặp trong $%d$ điểm nằm ngoài $%s$ (không có ba điểm nào thẳng hàng) ta được: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\n'
        '\\item Tính cả đường thẳng $%s$ (đi qua $%d$ điểm trên $%s$), tổng số đường thẳng phân biệt vẽ được là: $1 + %d + %d = %d$ (đường thẳng).\\\\\n'
        'Kiểm tra lại: Nếu không có ba điểm nào thẳng hàng thì qua $%d$ điểm vẽ được $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng). Do $%d$ điểm trên $%s$ thẳng hàng nên giảm đi $\\dfrac{%d \\cdot %d}{2} - 1 = %d$ (đường thẳng). Ta có $%d - %d = %d$ (đường thẳng), hoàn toàn khớp với kết quả trên.\n'
        '\\end{enumEX}'
    ) % (n, d, m, d, n, m, cross, m, d, m, m - 1, c_m, d, n, d, cross, c_m, total, n + m, n + m, n + m - 1, c_nm, n, d, n, n - 1, loss_n, c_nm, loss_n, total)
    return _p4_wrap(noidungcauhoi, loigiai)
