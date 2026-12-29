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

def bt_dang6_p3_b1_c8_hh6(self):
    u = random.choice([2, 3, 4, 5])
    v = random.choice([2, 3, 4, 5])
    w = random.choice([2, 3, 4])
    ans = 3 + u + v + w + u * v + v * w + w * u
    N = 3 + u + v + w
    kq_str = str(ans)
    noidungcauhoi = ('Cho ba điểm $A, B, C$ không thẳng hàng. Trên đoạn thẳng $AB$ lấy thêm $%d$ điểm phân biệt (khác $A, B$), trên đoạn thẳng $BC$ lấy thêm $%d$ điểm phân biệt (khác $B, C$), trên đoạn thẳng $CA$ lấy thêm $%d$ điểm phân biệt (khác $C, A$). Biết không có ba điểm nào thuộc ba đoạn thẳng khác nhau thẳng hàng. Hỏi từ tất cả $%d$ điểm đã cho vẽ được bao nhiêu đường thẳng phân biệt đi qua ít nhất hai điểm?' % (u, v, w, N))
    c_N = int(sp.binomial(N, 2))
    loss_u = int(sp.binomial(u + 2, 2)) - 1
    loss_v = int(sp.binomial(v + 2, 2)) - 1
    loss_w = int(sp.binomial(w + 2, 2)) - 1
    loigiai = (
        'Tổng số điểm đã cho là $3 + %d + %d + %d = %d$ (điểm).\\\\\n'
        'Nếu không có ba điểm nào thẳng hàng thì vẽ được: $\\dfrac{%d \\cdot %d}{2} = %d$ (đường thẳng).\\\\\n'
        'Do các điểm nằm trên cùng một cạnh tạo thành đúng $1$ đường thẳng nên số đường thẳng giảm đi lần lượt là:\\\\\n'
        '- Trên đường thẳng $AB$ (có $%d$ điểm): giảm $\\dfrac{%d \\cdot %d}{2} - 1 = %d$ (đường thẳng).\\\\\n'
        '- Trên đường thẳng $BC$ (có $%d$ điểm): giảm $\\dfrac{%d \\cdot %d}{2} - 1 = %d$ (đường thẳng).\\\\\n'
        '- Trên đường thẳng $CA$ (có $%d$ điểm): giảm $\\dfrac{%d \\cdot %d}{2} - 1 = %d$ (đường thẳng).\\\\\n'
        'Vậy số đường thẳng phân biệt vẽ được là: $%d - (%d + %d + %d) = %d$ (đường thẳng).'
    ) % (u, v, w, N, N, N - 1, c_N, u + 2, u + 2, u + 1, loss_u, v + 2, v + 2, v + 1, loss_v, w + 2, w + 2, w + 1, loss_w, c_N, loss_u, loss_v, loss_w, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
