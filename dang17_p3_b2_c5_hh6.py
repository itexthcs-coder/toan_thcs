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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

def bt_dang17_p3_b2_c5_hh6(self):
    # Dạng 17: Bài toán thực tế đếm mã khóa điện tử LED 7 thanh có tâm đối xứng (TikZ)
    sym_self = ['0', '2', '5', '8']
    asym_pool = ['3', '4', '7']
    k = random.choice([2, 3, 4])
    has_69 = random.choice([True, False])
    m = random.choice([2, 3])
    chosen_self = random.sample(sym_self, k)
    chosen_asym = random.sample(asym_pool, m)
    all_digits = chosen_self + (['6', '9'] if has_69 else []) + chosen_asym
    all_digits_sorted = sorted(all_digits)
    digits_str = ', '.join(all_digits_sorted)

    outer_choices = k + (2 if has_69 else 0)
    ans = outer_choices * k
    kq_str = str(ans)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round]\n'
        '\\foreach \\x/\\lbl in {0/0, 1.3/2, 2.6/3, 3.9/4, 5.2/5, 6.5/6, 7.8/7, 9.1/8, 10.4/9}{\n'
        '  \\draw[gray!25, thin] (\\x,0) rectangle (\\x+0.6,1.1);\n'
        '  \\node at (\\x+0.3,-0.4) {$\\lbl$};\n'
        '}\n'
        '\\draw[line width=1.6pt] (0,0)--(0.6,0)--(0.6,1.1)--(0,1.1)--cycle;\n'
        '\\draw[line width=1.6pt] (1.3,1.1)--(1.9,1.1)--(1.9,0.55)--(1.3,0.55)--(1.3,0)--(1.9,0);\n'
        '\\draw[line width=1.6pt] (2.6,1.1)--(3.2,1.1)--(3.2,0)--(2.6,0) (2.6,0.55)--(3.2,0.55);\n'
        '\\draw[line width=1.6pt] (3.9,1.1)--(3.9,0.55)--(4.5,0.55) (4.5,1.1)--(4.5,0);\n'
        '\\draw[line width=1.6pt] (5.8,1.1)--(5.2,1.1)--(5.2,0.55)--(5.8,0.55)--(5.8,0)--(5.2,0);\n'
        '\\draw[line width=1.6pt] (7.1,1.1)--(6.5,1.1)--(6.5,0)--(7.1,0)--(7.1,0.55)--(6.5,0.55);\n'
        '\\draw[line width=1.6pt] (7.8,1.1)--(8.4,1.1)--(8.4,0);\n'
        '\\draw[line width=1.6pt] (9.1,0)--(9.7,0)--(9.7,1.1)--(9.1,1.1)--cycle (9.1,0.55)--(9.7,0.55);\n'
        '\\draw[line width=1.6pt] (10.4,0)--(11.0,0)--(11.0,1.1)--(10.4,1.1)--(10.4,0.55)--(11.0,0.55);\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    extra_note = ' (chú ý khi quay $180^\\circ$ chữ số $6$ và $9$ biến đổi qua lại thành nhau)' if has_69 else ''
    noidungcauhoi = (
        'Trên màn hình LED $7$ thanh như hình minh họa dưới đây, một khóa số điện tử sử dụng mật khẩu gồm $3$ chữ số lấy từ tập $\\{%s\\}$ (các chữ số được phép lặp lại, chữ số đầu có thể là $0$). Có thể lập được bao nhiêu mật khẩu gồm $3$ chữ số sao cho cả dãy số hiển thị trên màn hình có tâm đối xứng%s?\n%s'
        % (digits_str, extra_note, tikz)
    )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    self_list_str = ', '.join(sorted(chosen_self))
    if has_69:
        loigiai = (
            'Khi quay một chữ số LED nửa vòng quanh tâm của nó: các chữ số tự chồng khít lên chính nó trong tập trên là $%s$ (có $%s$ chữ số), và cặp $6$ với $9$ quay $180^\\circ$ sẽ biến đổi qua lại thành nhau; các chữ số còn lại không tạo thành chữ số hợp lệ.\\\\'
            'Để mật khẩu $3$ chữ số $\\overline{ABC}$ có tâm đối xứng quanh tâm chữ số giữa $B$:\\\\'
            '- Chữ số giữa $B$ phải tự đối xứng tâm nên có $%s$ cách chọn ($%s$).\\\\'
            '- Chữ số đầu $A$ có thể chọn từ $%s$ chữ số trên cộng thêm $6$ hoặc $9$, tức có $%s$ cách chọn (khi đã chọn $A$, chữ số cuối $C$ được xác định duy nhất sao cho đối xứng $180^\\circ$ với $A$).\\\\'
            'Tổng số mật khẩu thỏa mãn là: $%s \\cdot %s = %s$ (mật khẩu).'
            % (self_list_str, k, k, self_list_str, k, outer_choices, outer_choices, k, kq_str)
        )
    else:
        loigiai = (
            'Trong tập đã cho, các chữ số LED tự có tâm đối xứng khi quay $180^\\circ$ là: $%s$ (gồm $%s$ chữ số); các chữ số còn lại không đối xứng tâm cũng không quay thành chữ số khác trong tập.\\\\'
            'Để mật khẩu $3$ chữ số $\\overline{ABC}$ có tâm đối xứng quanh tâm chữ số $B$:\\\\'
            '- Chữ số giữa $B$ có $%s$ cách chọn.\\\\'
            '- Chữ số đầu $A$ có $%s$ cách chọn, và chữ số cuối $C$ phải trùng đúng với ảnh quay $180^\\circ$ của $A$ (tức trùng $A$, chỉ có $1$ cách).\\\\'
            'Tổng số mật khẩu thỏa mãn là: $%s \\cdot %s = %s$ (mật khẩu).'
            % (self_list_str, k, k, k, k, k, kq_str)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
