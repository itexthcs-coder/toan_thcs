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

def bt_dang12_p4_b4_c4_hh7(self):
    # Dạng 12: So sánh độ dài cạnh dựa vào tam giác vuông bằng nhau
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ab = random.randint(4, 7)
        ac = ab + random.randint(3, 6)

        hinh_ve = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (A) at (0,3.5);\n'
            '\\coordinate (B) at (-2,0);\n'
            '\\coordinate (C) at (4,0);\n'
            '\\coordinate (D) at (0.4,0);\n'
            '\\coordinate (E) at (2.56,1.26);\n'
            '\\coordinate (H) at (0.14,2.28);\n'
            '\\draw[line width=1pt] (A)--(B)--(C)--cycle;\n'
            '\\draw[line width=1pt] (A)--(D);\n'
            '\\draw[line width=1pt, dashed] (B)--(H)--(E);\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below left] {$B$};\n'
            '\\fill (C) circle (1pt) node[below right] {$C$};\n'
            '\\fill (D) circle (1pt) node[below] {$D$};\n'
            '\\fill (E) circle (1pt) node[above right] {$E$};\n'
            '\\fill (H) circle (1pt) node[left] {$H$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Cho tam giác $ABC$ có $AB = %s\\text{ cm}$, $AC = %s\\text{ cm}$ ($AB < AC$), tia phân giác $AD$ ($D \\in BC$). '
            'Trên cạnh $AC$ lấy điểm $E$ sao cho $AE = AB$. Kẻ $BH \\perp AD$ tại $H$ và $EK \\perp AD$ tại $K$.\\* '
            'a) Chứng minh $\\Delta ABH = \\Delta AEK$, từ đó chứng minh điểm $H$ trùng với điểm $K$ và $AD$ là đường trung trực của $BE$.\\* '
            'b) Chứng minh $DC > DB$ thông qua việc so sánh hai cạnh góc vuông tương ứng trong các tam giác vuông.'
            '%s'
            % (ab, ac, hinh_ve)
        )

        loigiai = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|}\n'
            '\\hline\n'
            '\\textbf{Cặp tam giác vuông} & \\textbf{Yếu tố bằng nhau} & \\textbf{Trường hợp} \\\\ \n'
            '\\hline\n'
            '$\\Delta ABH$ và $\\Delta AEK$ & $\\widehat{AHB} = \\widehat{AKE} = 90^\\circ$; $AB = AE = %s\\text{ cm}$; $\\widehat{BAH} = \\widehat{EAK}$ & Cạnh huyền -- góc nhọn \\\\ \n'
            '\\hline\n'
            '$\\Delta BHD$ và $\\Delta EHD$ & $\\widehat{BHD} = \\widehat{EHD} = 90^\\circ$; $HB = HE$; $HD$ chung & Hai cạnh góc vuông \\\\ \n'
            '\\hline\n'
            '\\end{tabular}\n'
            '\\end{center}\\* '
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Xét hai tam giác vuông $\\Delta ABH$ (vuông tại $H$) và $\\Delta AEK$ (vuông tại $K$), ta có:\\* '
            '$AB = AE = %s\\text{ cm}$ (theo giả thiết);\\* '
            '$\\widehat{BAH} = \\widehat{EAK}$ (vì $AD$ là tia phân giác của $\\widehat{BAC}$).\\* '
            'Vậy $\\Delta ABH = \\Delta AEK$ (cạnh huyền -- góc nhọn), suy ra $AH = AK$.\\* '
            'Vì $H$ và $K$ cùng nằm trên tia $AD$ và $AH = AK$ nên điểm $H$ trùng với điểm $K$.\\* '
            'Khi đó $BH = EH$ và $AD \\perp BE$ tại $H$, suy ra $AD$ là đường trung trực của đoạn thẳng $BE$.\n'
            '\\item Vì $H$ trùng với $K$ nên $\\widehat{BHD} = \\widehat{EHD} = 90^\\circ$.\\* '
            'Xét hai tam giác vuông $\\Delta BHD$ và $\\Delta EHD$ (cùng vuông tại $H$), có $HB = HE$ và $HD$ là cạnh chung.\\* '
            'Vậy $\\Delta BHD = \\Delta EHD$ (hai cạnh góc vuông), suy ra $DB = DE$ và $\\widehat{HBD} = \\widehat{HED}$.\\* '
            'Ta có $\\widehat{CED} = 180^\\circ - \\widehat{AED} = 180^\\circ - \\widehat{ABD} > 90^\\circ$ (vì $\\widehat{ABD} < 90^\\circ$ trong tam giác có $AB < AC$, hoặc xét góc ngoài $\\widehat{AED} = \\widehat{ABD} > \\widehat{ACB}$ nên $\\widehat{DEC}$ là góc tù).\\* '
            'Trong $\\Delta DEC$, góc $\\widehat{DEC}$ là góc tù nên cạnh đối diện $DC$ là cạnh lớn nhất, suy ra $DC > DE$.\\* '
            'Mà $DB = DE$ nên $DC > DB$.\n'
            '\\end{enumEX}'
            % (ab, ab)
        )

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
