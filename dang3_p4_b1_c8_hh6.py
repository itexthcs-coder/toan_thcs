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

def bt_dang3_p4_b1_c8_hh6(self):
    n = random.choice([5, 6])
    pts = ['A', 'B', 'C', 'D', 'E', 'F'][:n]
    pts_str = ', '.join(pts)
    pairs = []
    for i in range(n):
        for j in range(i + 1, n):
            pairs.append('$%s%s$' % (pts[i], pts[j]))
    pairs_str = ', '.join(pairs)
    c_n = int(sp.binomial(n, 2))
    c_n2 = int(sp.binomial(n + 2, 2))
    noidungcauhoi = (
        'Cho $%d$ điểm phân biệt %s, trong đó không có ba điểm nào thẳng hàng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Liệt kê đầy đủ tên tất cả các đường thẳng phân biệt đi qua từng cặp điểm trong $%d$ điểm đã cho và đếm số đường thẳng.\n'
        '\\item Sử dụng công thức đếm để kiểm tra lại kết quả ở câu a). Nếu bổ sung thêm $2$ điểm phân biệt nữa sao cho trong tất cả $%d$ điểm vẫn không có ba điểm nào thẳng hàng thì vẽ được tất cả bao nhiêu đường thẳng?\n'
        '\\end{enumEX}'
    ) % (n, ', '.join('$%s$' % p for p in pts), n, n + 2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì không có ba điểm nào thẳng hàng nên mỗi cặp hai điểm khác nhau xác định một đường thẳng riêng biệt. Ta liệt kê được tất cả %s (tất cả có $%d$ đường thẳng phân biệt).\n'
        '\\item Theo công thức: từ mỗi điểm trong $%d$ điểm nối với $%d - 1 = %d$ điểm còn lại, mỗi đường thẳng được tính $2$ lần nên số đường thẳng là $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng), khớp hoàn toàn với câu a).\\\\\n'
        'Nếu bổ sung thêm $2$ điểm mới thành $%d + 2 = %d$ điểm không có ba điểm nào thẳng hàng thì số đường thẳng vẽ được là: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\n'
        '\\end{enumEX}'
    ) % (pairs_str, c_n, n, n, n - 1, n, n - 1, c_n, n, n + 2, n + 2, n + 1, c_n2)
    return _p4_wrap(noidungcauhoi, loigiai)
