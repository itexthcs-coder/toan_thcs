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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
### CÔNG CỤ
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang16_p4_b3_c4_hh7(self):
    # Dạng 16: Bài toán thực tế đo chiều rộng hồ nước gián tiếp (c.g.c)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        len_CA = random.randint(80, 150)
        len_CB = random.randint(90, 160)
        len_DE = random.randint(110, 190)

        tikz_code = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (C) at (0,0);\n"
            "\\coordinate (A) at (-2.2,1.6);\n"
            "\\coordinate (B) at (2.2,1.6);\n"
            "\\coordinate (D) at (2.2,-1.6);\n"
            "\\coordinate (E) at (-2.2,-1.6);\n"
            "\\draw[line width=1pt, dashed] (A)--(B);\n"
            "\\draw[line width=1pt] (A)--(D) (B)--(E) (D)--(E);\n"
            "\\fill (C) circle (1pt) node[left] {$C$};\n"
            "\\fill (A) circle (1pt) node[above left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (D) circle (1pt) node[below right] {$D$};\n"
            "\\fill (E) circle (1pt) node[below left] {$E$};\n"
            "\\node[above] at (0,1.6) {Hồ nước};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            '''Để đo chiều rộng của một hồ nước giữa hai điểm $A$ và $B$ nằm ở hai bên bờ hồ mà không thể bơi qua để đo trực tiếp, một nhóm kĩ sư trắc địa thực hiện như sau: Họ chọn một điểm $C$ trên bãi đất trống sao cho từ $C$ có thể nhìn thấy và đi thẳng tới cả $A$ và $B$, đo được $CA = %s\\text{ m}$ và $CB = %s\\text{ m}$. Tiếp đó, họ cắm cọc tại điểm $D$ trên tia đối của tia $CA$ sao cho $CD = CA$, và cắm cọc tại điểm $E$ trên tia đối của tia $CB$ sao cho $CE = CB$. \\\\*
            a) Hãy giải thích vì sao nhóm kĩ sư chỉ cần đo khoảng cách giữa hai cọc $D$ và $E$ là biết được chính xác chiều rộng $AB$ của hồ nước? \\\\*
            b) Biết khoảng cách đo được giữa hai cọc $D$ và $E$ là $%s\\text{ m}$. Tính chiều rộng $AB$ của hồ nước và tổng chiều dài dây đo cần dùng cho hai đoạn $AD$ và $BE$.
            %s'''
            % (len_CA, len_CB, len_DE, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Xét $\\Delta CAB$ và $\\Delta CDE$ có:\\\\*
            $CA = CD = %s\\text{ m}$ (theo cách cắm cọc);\\\\*
            $\\widehat{ACB} = \\widehat{DCE}$ (hai góc đối đỉnh vì $D$ thuộc tia đối của tia $CA$ và $E$ thuộc tia đối của tia $CB$);\\\\*
            $CB = CE = %s\\text{ m}$ (theo cách cắm cọc).\\\\*
            Vậy $\\Delta CAB = \\Delta CDE$ (c.g.c).\\\\*
            Suy ra $AB = DE$ (hai cạnh tương ứng). Do đó, chỉ cần đo khoảng cách giữa hai cọc $D$ và $E$ trên bãi đất trống là biết được chính xác chiều rộng $AB$ của hồ nước.
            \\item Vì $AB = DE$ nên chiều rộng của hồ nước là $AB = %s\\text{ m}$.\\\\*
            Ta có: $AD = CA + CD = %s + %s = %s\\text{ m}$ và $BE = CB + CE = %s + %s = %s\\text{ m}$.\\\\*
            Tổng chiều dài dây đo cho hai đoạn $AD$ và $BE$ là: $%s + %s = %s\\text{ m}$.
            \\end{enumEX}'''
            % (len_CA, len_CB, len_DE, len_CA, len_CA, 2 * len_CA, len_CB, len_CB, 2 * len_CB, 2 * len_CA, 2 * len_CB, 2 * (len_CA + len_CB))
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n\\loigiai{\n' +
        str(loigiai) + '\n}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
