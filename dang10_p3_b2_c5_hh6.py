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

def bt_dang10_p3_b2_c5_hh6(self):
    # Dạng 10: Tính diện tích phần cần tô thêm tối thiểu để hình vừa có tâm đối xứng O vừa có trục đối xứng d (TikZ)
    # Luoi (-3,-2) den (3,2), tam O(0,0), truc ngang d la y=0.
    # O xam co dinh: (-3,1), (-2,0), (1,0), (1,1).
    # Doi xung qua y=0 va O(0,0) doi hoi doi xung ca hai truc x=0 va y=0:
    # (-3,1) -> nhom 4 o: (-3,1), (-3,-2), (2,1), (2,-2) [da co 1, thieu 3]
    # (-2,0) -> nhom 4 o: (-2,0), (-2,-1), (1,0), (1,-1) [da co 2, thieu 2]
    # (1,1)  -> nhom 4 o: (1,1), (1,-2), (-2,1), (-2,-2) [da co 1, thieu 3]
    # Kiem tra cac nhom roi nhau hoan toan!
    # Tong so o thieu toi thieu = 3 + 2 + 3 = 8 o! Tong so o hoan chinh = 4 + 8 = 12 o.
    k = random.choice([1, 2, 3, 4, 5, 6, 7])
    ask_add = random.choice([True, False])
    if ask_add:
        area = 8 * k * k
    else:
        area = 12 * k * k
    kq_str = str(area)

    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=0.62, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\foreach \\x/\\y in {-3/1, -2/0, 1/0, 1/1}{\n'
        '  \\fill[black!30] (\\x,\\y) rectangle (\\x+1,\\y+1);\n'
        '}\n'
        '\\draw[step=1cm, black!60, thin] (-3,-2) grid (3,2);\n'
        '\\draw[line width=1.1pt, dashed] (-3.5,0)--(3.5,0) node[right] {$d$};\n'
        '\\fill (0,0) circle (2.2pt) node[below left] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )

    if ask_add:
        noidungcauhoi = (
            'Trên lưới ô vuông gồm các ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$, cho phần hình tô xám gồm $4$ ô vuông nhỏ, đường thẳng $d$ và điểm $O$ nằm trên $d$ (như hình vẽ). Cần tô thêm ít nhất bao nhiêu xăng-ti-mét vuông nữa để hình thu được vừa có tâm đối xứng $O$, vừa có trục đối xứng $d$?\n%s'
            % (k, tikz)
        )
        loigiai = (
            'Để hình có cả trục đối xứng $d$ và tâm đối xứng $O$, hình cũng phải nhận đường thẳng thẳng đứng qua $O$ làm trục đối xứng, tức mỗi ô ở một góc phần tư phải có đủ $4$ ô tương ứng ở cả $4$ góc phần tư:\\\\'
            '- Ô ở góc ngoài cùng bên trái phía trên cần thêm $3$ ô đối xứng tương ứng.\\\\'
            '- Hai ô sát đường thẳng $d$ ở hàng gần trục $d$ cần thêm $2$ ô nữa để đủ bộ $4$ ô.\\\\'
            '- Ô ở hàng trên thuộc góc phần tư thứ nhất cần thêm $3$ ô nữa để đủ bộ $4$ ô.\\\\'
            'Vậy cần tô thêm ít nhất $3 + 2 + 3 = 8$ ô vuông nhỏ. Diện tích phần tô thêm là: $8 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (k, kq_str, kq_str)
        )
    else:
        noidungcauhoi = (
            'Trên lưới ô vuông gồm các ô vuông nhỏ có cạnh bằng $%s\\text{ cm}$, cho phần hình tô xám gồm $4$ ô vuông nhỏ, đường thẳng $d$ và điểm $O$ nằm trên $d$ (như hình vẽ). Khi tô thêm ít nhất số ô vuông nhỏ để hình thu được vừa có tâm đối xứng $O$, vừa có trục đối xứng $d$ thì diện tích của hình hoàn chỉnh bằng bao nhiêu xăng-ti-mét vuông?\n%s'
            % (k, tikz)
        )
        loigiai = (
            'Để hình có cả trục đối xứng $d$ và tâm đối xứng $O$, mỗi ô phải xuất hiện thành bộ $4$ ô đối xứng qua cả $d$ và đường thẳng vuông góc với $d$ tại $O$.\\\\'
            'Từ $4$ ô ban đầu, ta cần tô thêm ít nhất $8$ ô nữa để tạo thành $3$ bộ $4$ ô, tức tổng cộng có $12$ ô vuông nhỏ.\\\\'
            'Diện tích hình hoàn chỉnh là: $12 \\cdot %s^2 = %s\\text{ (cm}^2\\text{)}$.\\\\'
            'Vậy đáp án là $%s$.'
            % (k, kq_str, kq_str)
        )

    dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{ \n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
