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
def bt_dang14_p4_b2_c8_hh6(self):
    b = random.choice([2, 3, 4, 5])
    d = random.choice([2, 4, 6])
    a = b + d
    total_ab = a + b
    total_rays = 2 * (total_ab + 1)
    pairs_before = a * b
    a_new = a - 1
    b_new = b + 1
    pairs_after = a_new * b_new
    inc_pairs = pairs_after - pairs_before
    noidungcauhoi = (
        'Trên đường thẳng $xy$ lấy điểm $O$. Lấy $%d$ điểm phân biệt (đều khác $O$) trên hai tia đối nhau $Ox$ và $Oy$ sao cho số điểm lấy trên tia $Ox$ nhiều hơn số điểm lấy trên tia $Oy$ là $%d$ điểm.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tìm số điểm đã lấy trên mỗi tia $Ox, Oy$ và tính tổng số tia phân biệt có gốc tại các điểm trên $xy$ (kể cả $O$).\n'
        '\\item Nếu bớt $1$ điểm trên tia $Ox$ (khác $O$) để chuyển sang đặt thêm $1$ điểm mới trên tia $Oy$ (khác $O$, không trùng các điểm cũ), thì tổng số tia phân biệt trên $xy$ có thay đổi không? Khi đó số cặp hai điểm mà $O$ nằm giữa chúng tăng thêm bao nhiêu cặp?\n'
        '\\end{enumEX}'
    ) % (total_ab, d)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số điểm trên tia $Ox$ là: $\\dfrac{%d + %d}{2} = %d$ (điểm).\\\\\n'
        'Số điểm trên tia $Oy$ là: $%d - %d = %d$ (điểm).\\\\\n'
        'Tổng số điểm trên đường thẳng $xy$ (kể cả $O$) là: $%d + 1 = %d$ (điểm).\\\\\n'
        'Mỗi điểm là gốc của $2$ tia đối nhau trên $xy$, nên tổng số tia phân biệt là: $2 \\cdot %d = %d$ (tia).\n'
        '\\item Sau khi bớt $1$ điểm ở tia $Ox$ và thêm $1$ điểm ở tia $Oy$, trên tia $Ox$ còn $%d$ điểm, trên tia $Oy$ có $%d$ điểm, nên tổng số điểm trên $xy$ (kể cả $O$) vẫn là $%d + %d + 1 = %d$ (điểm).\\\\\n'
        'Do đó tổng số tia phân biệt vẫn là $2 \\cdot %d = %d$ (tia), tức là không thay đổi.\\\\\n'
        '- Lúc đầu, số cặp hai điểm mà $O$ nằm giữa chúng là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        '- Lúc sau, số cặp hai điểm mà $O$ nằm giữa chúng là: $%d \\cdot %d = %d$ (cặp).\\\\\n'
        'Vậy số cặp điểm mà $O$ nằm giữa tăng thêm là: $%d - %d = %d$ (cặp).\n'
        '\\end{enumEX}'
    ) % (total_ab, d, a, a, d, b, total_ab, total_ab + 1, total_ab + 1, total_rays, a_new, b_new, a_new, b_new, total_ab + 1, total_ab + 1, total_rays, a, b, pairs_before, a_new, b_new, pairs_after, pairs_after, pairs_before, inc_pairs)
    return _p4_wrap(noidungcauhoi, loigiai)
