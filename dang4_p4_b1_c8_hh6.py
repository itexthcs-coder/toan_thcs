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

def bt_dang4_p4_b1_c8_hh6(self):
    a = random.choice([3, 4, 5])
    b = random.choice([3, 4, 5])
    c = random.choice([1, 2])
    N = a + b - 1 + c
    c_N = int(sp.binomial(N, 2))
    loss_a = int(sp.binomial(a, 2)) - 1
    loss_b = int(sp.binomial(b, 2)) - 1
    total = c_N - loss_a - loss_b
    c_c = int(sp.binomial(c, 2))
    cross_ab = (a - 1) * (b - 1)
    cross_c = c * (a + b - 1)
    noidungcauhoi = (
        'Cho hai đường thẳng phân biệt $d_1$ và $d_2$ cắt nhau tại điểm $O$. Trên đường thẳng $d_1$ lấy $%d$ điểm phân biệt (trong đó có điểm $O$), trên đường thẳng $d_2$ lấy $%d$ điểm phân biệt (trong đó cũng có điểm $O$). Ngoài ra còn có $%d$ điểm phân biệt nằm ngoài cả hai đường thẳng $d_1$ và $d_2$ sao cho ngoài các điểm trên $d_1$ và $d_2$ thì không có ba điểm nào thẳng hàng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hỏi có tất cả bao nhiêu điểm đã cho? Tính số đường thẳng nối các cặp điểm khác $O$ mà một điểm thuộc $d_1$ và một điểm thuộc $d_2$.\n'
        '\\item Tính tổng số đường thẳng phân biệt đi qua ít nhất hai điểm trong tất cả các điểm đã cho và kiểm chứng lại bằng hai cách.\n'
        '\\end{enumEX}'
    ) % (a, b, c)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì điểm $O$ nằm trên cả $d_1$ và $d_2$ nên số điểm nằm trên $d_1$ và $d_2$ là $%d + %d - 1 = %d$ (điểm). Tổng cộng có tất cả $%d + %d = %d$ (điểm).\\\\\n'
        'Trên $d_1$ có $%d$ điểm khác $O$, trên $d_2$ có $%d$ điểm khác $O$, nên số đường thẳng nối một điểm khác $O$ trên $d_1$ với một điểm khác $O$ trên $d_2$ là: $%d \\cdot %d = %d$ (đường thẳng).\n'
        '\\item \\textit{Cách 1 (Đếm trực tiếp theo nhóm):}\\\\\n'
        '- Hai đường thẳng $d_1$ và $d_2$: $2$ đường thẳng.\\\\\n'
        '- Đường thẳng nối điểm khác $O$ trên $d_1$ và $d_2$: $%d$ đường thẳng.\\\\\n'
        '- Đường thẳng nối $%d$ điểm ngoài với $%d$ điểm trên $d_1, d_2$: $%d \\cdot %d = %d$ (đường thẳng).\\\\\n'
        '- Đường thẳng nối giữa các điểm ngoài với nhau: $%d$ đường thẳng.\\\\\n'
        'Tổng số đường thẳng là: $2 + %d + %d + %d = %d$ (đường thẳng).\\\\\n'
        '\\textit{Cách 2 (Trừ phần trùng lặp):}\\\\\n'
        'Tổng cặp điểm là $\\dfrac{%d \\cdot %d}{2} = %d$. Số đường thẳng giảm đi trên $d_1$ là $\\dfrac{%d \\cdot %d}{2} - 1 = %d$, trên $d_2$ là $\\dfrac{%d \\cdot %d}{2} - 1 = %d$. Vậy số đường thẳng là $%d - %d - %d = %d$.\n'
        '\\end{enumEX}'
    ) % (a, b, a + b - 1, a + b - 1, c, N, a - 1, b - 1, a - 1, b - 1, cross_ab, cross_ab, c, a + b - 1, c, a + b - 1, cross_c, c_c, cross_ab, cross_c, c_c, total, N, N - 1, c_N, a, a - 1, loss_a, b, b - 1, loss_b, c_N, loss_a, loss_b, total)
    return _p4_wrap(noidungcauhoi, loigiai)
