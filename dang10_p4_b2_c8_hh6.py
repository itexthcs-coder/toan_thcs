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
def bt_dang10_p4_b2_c8_hh6(self):
    n = random.choice([5, 6, 7, 8, 9, 10])
    rays_collinear = 2 * (n - 1)
    rays_noncollinear = n * (n - 1)
    diff_rays = rays_noncollinear - rays_collinear
    noidungcauhoi = (
        'Cho $%d$ điểm phân biệt. Xét tất cả các tia phân biệt có gốc là một trong $%d$ điểm đã cho và đi qua ít nhất một điểm khác trong các điểm còn lại.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số tia phân biệt thu được trong hai trường hợp:\\\\\n'
        '- Trường hợp 1: Cả $%d$ điểm đó cùng nằm trên một đường thẳng $d$.\\\\\n'
        '- Trường hợp 2: Trong $%d$ điểm đó không có ba điểm nào thẳng hàng.\n'
        '\\item Số tia ở Trường hợp 2 nhiều hơn Trường hợp 1 bao nhiêu tia? Giải thích vì sao cùng từ $%d$ điểm phân biệt nhưng số tia phân biệt thu được lại chênh lệch như vậy.\n'
        '\\end{enumEX}'
    ) % (n, n, n, n, n)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số tia phân biệt trong mỗi trường hợp:\n'
        '\\begin{itemize}\n'
        '\\item Trường hợp 1 (cả $%d$ điểm thẳng hàng trên $d$): Hai điểm ngoài cùng mỗi điểm chỉ tạo ra $1$ tia hướng về các điểm còn lại trên $d$, còn $%d$ điểm ở giữa mỗi điểm tạo ra $2$ tia đối nhau trên $d$.\\\\\n'
        'Số tia phân biệt thu được là: $2 \\cdot 1 + 2 \\cdot %d = %d$ (tia).\n'
        '\\item Trường hợp 2 (không có ba điểm nào thẳng hàng): Từ mỗi điểm trong $%d$ điểm nối lần lượt tới $%d$ điểm còn lại đều tạo ra $%d$ tia phân biệt (vì không có hai tia nào cùng gốc lại cùng hướng).\\\\\n'
        'Số tia phân biệt thu được là: $%d \\cdot %d = %d$ (tia).\n'
        '\\end{itemize}\n'
        '\\item Trường hợp 2 nhiều hơn Trường hợp 1 số tia là: $%d - %d = %d$ (tia).\\\\\n'
        'Sự chênh lệch này xảy ra vì khi $%d$ điểm thẳng hàng (Trường hợp 1), nhiều điểm cùng nằm về một phía của một điểm gốc sẽ tạo ra các tia trùng nhau (ví dụ hai tia $AB$ và $AC$ khi $B, C$ nằm cùng phía đối với $A$ thực chất chỉ là một tia), làm giảm đáng kể số tia phân biệt so với khi không có ba điểm nào thẳng hàng.\n'
        '\\end{enumEX}'
    ) % (n, n - 2, n - 2, rays_collinear, n, n - 1, n - 1, n, n - 1, rays_noncollinear, rays_noncollinear, rays_collinear, diff_rays, n)
    return _p4_wrap(noidungcauhoi, loigiai)
