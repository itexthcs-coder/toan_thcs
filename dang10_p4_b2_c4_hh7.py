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
from mpl_toolkits.mplot3d import Axes3D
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

def bt_dang10_p4_b2_c4_hh7(self):
    # Dạng 10: Bài toán hai tam giác chồng lấn có chung phần góc ở đỉnh
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        oa_val = random.choice([3, 4, 5])
        ab_val = random.choice([2, 3, 4])
        ob_val = oa_val + ab_val
        ad_val = random.choice([5, 6, 7])
        goc_oad = random.choice([105, 110, 115, 120])
        goc_dab = 180 - goc_oad

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,0);\n'
            '\\coordinate (A) at (2.2,0);\n'
            '\\coordinate (B) at (4.5,0);\n'
            '\\coordinate (C) at (1.3,1.8);\n'
            '\\coordinate (D) at (2.7,3.7);\n'
            '\\draw[line width=1pt] (O)--(B) (O)--(D) (A)--(D) (C)--(B);\n'
            '\\fill (O) circle (1pt) node[below left] {$O$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (C) circle (1pt) node[above left] {$C$};\n'
            '\\fill (D) circle (1pt) node[above left] {$D$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            '''Cho góc $\\widehat{xOy}$. Trên tia $Ox$ lấy hai điểm $A, B$ ($A$ nằm giữa $O$ và $B$), trên tia $Oy$ lấy hai điểm $C, D$ ($C$ nằm giữa $O$ và $D$) sao cho $OA = OC = %s\\text{ cm}$, $AB = CD = %s\\text{ cm}$ và $AD = BC = %s\\text{ cm}$. Biết $\\widehat{OAD} = %s^\\circ$.\\*
            %s
            \\begin{enumEX}[a)]{1}
            \\item Chứng minh rằng $OB = OD$.
            \\item Chứng minh rằng $\\Delta OAD = \\Delta OCB$, từ đó suy ra $\\widehat{OAD} = \\widehat{OCB}$.
            \\item Tính số đo góc $\\widehat{DCB}$.
            \\end{enumEX}'''
            % (oa_val, ab_val, ad_val, goc_oad, tikz_code)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
            \\item Vì điểm $A$ nằm giữa $O$ và $B$ nên $OB = OA + AB = %s + %s = %s\\text{ cm}$.\\*
            Vì điểm $C$ nằm giữa $O$ và $D$ nên $OD = OC + CD = %s + %s = %s\\text{ cm}$.\\*
            Vậy $OB = OD = %s\\text{ cm}$.
            \\item Xét $\\Delta OAD$ và $\\Delta OCB$ có:\\*
            $OA = OC = %s\\text{ cm}$ (giả thiết);\\*
            $OD = OB = %s\\text{ cm}$ (chứng minh ở câu a);\\*
            $AD = CB = %s\\text{ cm}$ (giả thiết).\\*
            Vậy $\\Delta OAD = \\Delta OCB$ (c.c.c).\\*
            Suy ra hai góc tương ứng bằng nhau: $\\widehat{OAD} = \\widehat{OCB}$.
            \\item Theo chứng minh ở câu b, ta có $\\widehat{OCB} = \\widehat{OAD} = %s^\\circ$.\\*
            Vì hai góc $\\widehat{OCB}$ và $\\widehat{DCB}$ là hai góc kề bù nên:\\*
            $\\widehat{OCB} + \\widehat{DCB} = 180^\\circ \\Rightarrow \\widehat{DCB} = 180^\\circ - %s^\\circ = %s^\\circ$.
            \\end{enumEX}'''
            % (oa_val, ab_val, ob_val, oa_val, ab_val, ob_val, ob_val, oa_val, ob_val, ad_val, goc_oad, goc_oad, goc_dab)
        )

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '\n}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
