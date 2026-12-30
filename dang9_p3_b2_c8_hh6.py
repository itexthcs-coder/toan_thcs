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
def bt_dang9_p3_b2_c8_hh6(self):
    k = random.choice([2, 3, 4, 5, 6])
    m = random.choice([2, 3, 4, 5])
    c_bc = int(sp.binomial(k + 2, 3))
    c_ray = int(sp.binomial(m + 2, 3))
    ans = c_bc + k * c_ray
    kq_str = str(ans)
    noidungcauhoi = (
        'Cho tam giác $ABC$. Lấy $%d$ điểm phân biệt $D_1, D_2, \\dots, D_{%d}$ đều nằm giữa hai điểm $B$ và $C$ trên cạnh $BC$. '
        'Vẽ $%d$ tia $AD_1, AD_2, \\dots, AD_{%d}$ và trên mỗi tia đó lấy thêm đúng $%d$ điểm phân biệt đều nằm giữa $A$ và $D_i$ ($i = 1, 2, \\dots, %d$). '
        'Hỏi trong tất cả các điểm đã cho (tính cả ba đỉnh $A, B, C$), có bao nhiêu bộ ba điểm thẳng hàng (không phân biệt thứ tự)?'
    ) % (k, k, k, k, m, k)
    loigiai = (
        'Các bộ ba điểm thẳng hàng trên hình chỉ có thể nằm trên cạnh $BC$ hoặc nằm trên một trong $%d$ tia $AD_1, \\dots, AD_{%d}$ (trên các cạnh $AB, AC$ chỉ có $2$ điểm nên không tạo thành bộ ba):\\\\\n'
        '- Trên cạnh $BC$ có $%d + 2 = %d$ điểm (gồm $B, C$ và $%d$ điểm $D_i$), tạo thành: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba điểm thẳng hàng).\\\\\n'
        '- Trên mỗi tia $AD_i$ có $%d + 2 = %d$ điểm (gồm $A, D_i$ và $%d$ điểm nằm giữa), tạo thành: $\\dfrac{%d \\cdot %d \\cdot %d}{6} = %d$ (bộ ba). Với $%d$ tia như vậy có: $%d \\cdot %d = %d$ (bộ ba).\\\\\n'
        'Vậy tổng số bộ ba điểm thẳng hàng là: $%d + %d = %d$ (bộ ba).'
    ) % (k, k, k, k + 2, k, k + 2, k + 1, k, c_bc, m, m + 2, m, m + 2, m + 1, m, c_ray, k, k, c_ray, k * c_ray, c_bc, k * c_ray, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
