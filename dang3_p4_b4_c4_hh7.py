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

def bt_dang3_p4_b4_c4_hh7(self):
    # Dạng 3: Dựng đường phụ tạo cặp tam giác vuông bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bh = random.randint(2, 6)
        ck = random.randint(3, 8)
        hk = bh + ck

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (H) at (0,0);\n'
            '\\coordinate (A) at (1.5,0);\n'
            '\\coordinate (K) at (4.5,0);\n'
            '\\coordinate (B) at (0,3);\n'
            '\\coordinate (C) at (4.5,1.5);\n'
            '\\draw[line width=1pt] (-0.8,0)--(5.3,0) node[below] {$d$};\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (B)--(H) (C)--(K);\n'
            '\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n'
            '\\draw[line width=1pt] (4.5,0.25)--(4.25,0.25)--(4.25,0);\n'
            '\\fill (H) circle (1pt) node[below] {$H$};\n'
            '\\fill (A) circle (1pt) node[below] {$A$};\n'
            '\\fill (K) circle (1pt) node[below] {$K$};\n'
            '\\fill (B) circle (1pt) node[above left] {$B$};\n'
            '\\fill (C) circle (1pt) node[above right] {$C$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ vuông cân tại $A$. Qua đỉnh $A$ kẻ đường thẳng $d$ bất kì không cắt cạnh $BC$. '
            'Kẻ $BH \\perp d$ tại $H$ và $CK \\perp d$ tại $K$. Biết $BH = %s\\text{ cm}$ và $CK = %s\\text{ cm}$.\\* '
            'a) Chứng minh $\\Delta ABH = \\Delta CAK$.\\* '
            'b) Tính độ dài đoạn thẳng $HK$ và chứng minh rằng tổng $BH + CK$ luôn bằng $HK$ khi đường thẳng $d$ quay quanh $A$ (không cắt cạnh $BC$).'
            '%s'
            % (bh, ck, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Đoạn thẳng} & \\textbf{Độ dài} & \\textbf{Cơ sở suy luận} \\\\ \n'
            '\\hline\n'
            '$BH$ & $%s\\text{ cm}$ & Giả thiết \\\\ \n'
            '\\hline\n'
            '$CK$ & $%s\\text{ cm}$ & Giả thiết \\\\ \n'
            '\\hline\n'
            '$AK$ & $%s\\text{ cm}$ & $AK = BH$ (hai cạnh tương ứng) \\\\ \n'
            '\\hline\n'
            '$AH$ & $%s\\text{ cm}$ & $AH = CK$ (hai cạnh tương ứng) \\\\ \n'
            '\\hline\n'
            '$HK$ & $%s\\text{ cm}$ & $HK = AH + AK = CK + BH$ \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Vì $\\Delta ABC$ vuông cân tại $A$ nên $AB = AC$ và $\\widehat{BAC} = 90^\\circ$.\\* '
            'Ta có $\\widehat{BAH} + \\widehat{BAC} + \\widehat{CAK} = 180^\\circ$ (kề bù), suy ra $\\widehat{BAH} + \\widehat{CAK} = 180^\\circ - 90^\\circ = 90^\\circ$.\\* '
            'Mặt khác, trong tam giác vuông $\\Delta ABH$ vuông tại $H$, ta có $\\widehat{BAH} + \\widehat{ABH} = 90^\\circ$.\\* '
            'Từ đó suy ra $\\widehat{ABH} = \\widehat{CAK}$ (cùng phụ với $\\widehat{BAH}$).\\* '
            'Xét hai tam giác vuông $\\Delta ABH$ (vuông tại $H$) và $\\Delta CAK$ (vuông tại $K$), ta có:\\* '
            '$AB = AC$ (chứng minh trên);\\* '
            '$\\widehat{ABH} = \\widehat{CAK}$ (chứng minh trên).\\* '
            'Vậy $\\Delta ABH = \\Delta CAK$ (cạnh huyền -- góc nhọn).\n'
            '\\item Từ $\\Delta ABH = \\Delta CAK$, ta suy ra $AH = CK = %s\\text{ cm}$ và $AK = BH = %s\\text{ cm}$ (các cạnh tương ứng).\\* '
            'Vì đường thẳng $d$ không cắt cạnh $BC$ nên điểm $A$ nằm giữa hai điểm $H$ và $K$.\\* '
            'Do đó: $HK = AH + AK = CK + BH = %s + %s = %s\\text{ (cm)}$.\\* '
            'Vậy tổng $BH + CK$ luôn bằng $HK$ với mọi vị trí của đường thẳng $d$ đi qua $A$ và không cắt cạnh $BC$.\n'
            '\\end{enumEX}'
            % (bh, ck, bh, ck, hk, ck, bh, ck, bh, hk)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
